// Firing Order — hybrid and electric page: one throttle, three cars (petrol, full hybrid, electric).
// Petrol: the site's engine model driving through its automatic gearbox.
// Hybrid: an electric motor alone at low power; the petrol engine starts when more power is asked, and its revs
//         follow the power, not the speed (a planetary gear set does the job of a gearbox).
// Electric: a motor whose whine follows the wheels, tyre and wind noise, and the artificial warning sound
//           (required at low speed) that you can switch off to compare.
// Lifting off slows the hybrid and the electric car by recharging the battery: the energy diagram shows it.
(function () {
  const LANG = document.documentElement.lang === "en" ? "en" : "fr";
  const T = {
    fr: { start: "Démarrer", stop: "Couper", kmh: " km/h", rpm: " tr/min", off: "arrêté",
      flow: { fuel: "Essence → moteur → roues", ev: "Batterie → moteur électrique → roues", both: "Moteur + batterie → roues", regen: "Roues → moteur électrique → batterie (recharge)", charge: "Moteur → générateur → batterie", idle: "À l'arrêt", coast: "Roue libre" },
      notes: {
        petrol: "Thermique : le moteur tourne toujours, même à l'arrêt, et la boîte change de rapport.",
        hybrid: "Hybride : à petite vitesse, la batterie suffit. Appuyez fort : le moteur à essence démarre, et son régime suit la puissance demandée, pas la vitesse.",
        electric: "Électrique : pas de ralenti, pas de rapports. Sous 20 km/h, la loi impose un son artificiel pour les piétons.",
      } },
    en: { start: "Start", stop: "Stop", kmh: " km/h", rpm: " rpm", off: "off",
      flow: { fuel: "Fuel → engine → wheels", ev: "Battery → electric motor → wheels", both: "Engine + battery → wheels", regen: "Wheels → electric motor → battery (charging)", charge: "Engine → generator → battery", idle: "Standing still", coast: "Coasting" },
      notes: {
        petrol: "Petrol: the engine always turns, even standing still, and the gearbox changes gear.",
        hybrid: "Hybrid: at low speed the battery is enough. Press hard: the petrol engine starts, and its revs follow the power asked for, not the speed.",
        electric: "Electric: no idle, no gears. Below 20 km/h the law requires an artificial sound for pedestrians.",
      } },
  }[LANG];
  const $ = id => document.getElementById(id);
  const box = $("ev-lab");
  if (!box) return;

  let mode = "electric", running = false, pedal = 0, speed = 0, soc = 0.6, avasOn = true;
  let ctx = null, nodes = null, raf = 0, last = 0;
  // Petrol engine of the site (an inline-4), used for the petrol car and the hybrid's engine.
  const ice = new FiringOrderAudio.EngineAudio();
  ice.setCylinders(4); ice.setTurbo("aucune"); ice.setExhaust("origine");
  ice.limiter = 6500; ice.redline = 6200; ice.idle = 800;
  let iceOn = false, iceRpm = 0;

  function noise(c) {
    const b = c.createBuffer(1, c.sampleRate * 2, c.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const s = c.createBufferSource(); s.buffer = b; s.loop = true; s.start(); return s;
  }
  function build() {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    const out = ctx.createGain(); out.gain.value = 0.9;
    const comp = ctx.createDynamicsCompressor(); out.connect(comp).connect(ctx.destination);
    const tone = (type, g0) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; g.gain.value = g0; o.connect(g).connect(out); o.start(); return { o, g }; };
    // Motor: a main electromagnetic tone and a harmonic; the inverter adds a thin high tone.
    const whine = tone("sine", 0), whine2 = tone("sine", 0), inverter = tone("triangle", 0);
    // Tyres and wind: broadband noise that grows with speed.
    const roadBp = ctx.createBiquadFilter(); roadBp.type = "lowpass"; roadBp.frequency.value = 900;
    const road = ctx.createGain(); road.gain.value = 0; noise(ctx).connect(roadBp).connect(road).connect(out);
    // Warning sound (AVAS): two soft tones a fifth apart, slightly beating, pitch rising with speed.
    const avasA = tone("triangle", 0), avasB = tone("sine", 0);
    nodes = { whine, whine2, inverter, roadBp, road, avasA, avasB };
  }

  // ---- simulation ----
  const MOTOR_RPM_PER_KMH = 95;          // about 9,500 rpm at 100 km/h through a single reduction gear
  function step(dt) {
    const p = pedal;
    let drive = 0, regen = 0;
    if (mode === "petrol") {
      ice.pedal = p; speed = ice.speed; iceRpm = ice.rpm;
    } else {
      // Same car mass for both: acceleration from the throttle, minus rolling and air drag; lifting off recharges.
      const maxAcc = mode === "electric" ? 11 : 8.5;          // km/h per second
      const drag = 0.25 + 0.00012 * speed * speed;
      if (p > 0.02) drive = p * maxAcc * Math.max(0.35, 1 - speed / 190);
      else if (speed > 1) regen = Math.min(speed, 4.5);
      speed = Math.max(0, speed + (drive - drag * (speed > 0 ? 1 : 0) - regen) * dt);
      if (mode === "hybrid") {
        // The engine starts when the driver asks for a lot of power, or at sustained speed; it stops when lifting off.
        const want = p > 0.45 || (speed > 70 && p > 0.15);
        if (want && !iceOn) { iceOn = true; ice.rpm = 900; }
        if (!want && iceOn && (p < 0.1 || speed < 55)) iceOn = false;
        const target = iceOn ? 1200 + 4200 * p : 0;
        iceRpm += (target - iceRpm) * Math.min(1, dt * (iceOn ? 2.5 : 4));
        ice.target = Math.max(ice.idle, iceRpm); ice.pedal = iceOn ? 0.15 + 0.6 * p : 0;
      }
      soc = Math.max(0.05, Math.min(0.95, soc - drive * dt * 0.0006 * (mode === "hybrid" && iceOn ? 0.3 : 1) + regen * dt * 0.0008 + (mode === "hybrid" && iceOn && p < 0.6 ? dt * 0.0015 : 0)));
    }
    return { drive, regen };
  }

  function sound(t) {
    if (!nodes) return;
    const ev = mode !== "petrol" && running, mr = speed * MOTOR_RPM_PER_KMH;
    const load = mode === "petrol" ? 0 : pedal;
    const f = Math.max(40, mr / 60 * 24);                        // a 24th-order electromagnetic tone
    nodes.whine.o.frequency.setTargetAtTime(f, t, 0.03);
    nodes.whine2.o.frequency.setTargetAtTime(f * 2.02, t, 0.03);
    nodes.inverter.o.frequency.setTargetAtTime(7800 + 600 * load, t, 0.05);
    const w = ev ? Math.min(1, speed / 12) * (0.012 + 0.03 * load) : 0;
    nodes.whine.g.gain.setTargetAtTime(w, t, 0.05);
    nodes.whine2.g.gain.setTargetAtTime(w * 0.35, t, 0.05);
    nodes.inverter.g.gain.setTargetAtTime(ev && speed > 0.5 ? 0.002 + 0.006 * load : 0, t, 0.05);
    const roadLevel = running ? Math.min(0.5, speed / 260) * (mode === "petrol" ? 0.6 : 1) : 0;
    nodes.road.gain.setTargetAtTime(roadLevel, t, 0.1);
    nodes.roadBp.frequency.setTargetAtTime(500 + speed * 9, t, 0.1);
    // AVAS: from standstill (when ready to drive) up to 20 km/h, fading out just above.
    const a = ev && avasOn && !(mode === "hybrid" && iceOn) ? Math.max(0, Math.min(1, (22 - speed) / 4)) : 0;
    const fa = 300 + speed * 12;
    nodes.avasA.o.frequency.setTargetAtTime(fa, t, 0.05);
    nodes.avasB.o.frequency.setTargetAtTime(fa * 1.5 + 1.5, t, 0.05);
    nodes.avasA.g.gain.setTargetAtTime(a * 0.05, t, 0.08);
    nodes.avasB.g.gain.setTargetAtTime(a * 0.03, t, 0.08);
  }

  // ---- display ----
  const flowEl = $("ev-flow"), speedEl = $("ev-speed"), motorEl = $("ev-motor"), engineEl = $("ev-engine"), socEl = $("ev-soc"), noteEl = $("ev-note");
  const arrows = [...box.querySelectorAll("[data-flow]")];
  function show(f) {
    speedEl.textContent = Math.round(speed) + T.kmh;
    motorEl.textContent = mode === "petrol" ? "—" : Math.round(speed * MOTOR_RPM_PER_KMH / 10) * 10 + T.rpm;
    const er = mode === "petrol" ? (running ? ice.rpm : 0) : mode === "hybrid" && iceOn ? iceRpm : 0;
    engineEl.textContent = er > 0 ? (Math.round(er / 10) * 10).toLocaleString(LANG === "en" ? "en-US" : "fr-FR") + T.rpm : (mode === "electric" ? "—" : T.off);
    motorEl.textContent = motorEl.textContent.replace(/\B(?=(\d{3})+(?!\d))/g, LANG === "en" ? "," : " ");
    socEl.style.setProperty("--soc", soc);
    socEl.querySelector("span").textContent = Math.round(soc * 100) + " %";
    let k = "idle";
    if (!running) k = "idle";
    else if (mode === "petrol") k = pedal > 0.02 ? "fuel" : speed > 0.5 ? "coast" : "idle";
    else if (f.regen > 0) k = "regen";
    else if (f.drive > 0) k = mode === "hybrid" && iceOn ? (pedal < 0.6 ? "charge" : "both") : "ev";
    else k = speed > 0.5 ? "coast" : "idle";
    flowEl.textContent = T.flow[k];
    const on = { fuel: ["tank", "ice", "wheels"], ev: ["batt", "motor", "wheels"], both: ["tank", "ice", "batt", "motor", "wheels"], regen: ["wheels", "motor", "batt", "back"], charge: ["tank", "ice", "gen", "batt", "motor", "wheels"], idle: [], coast: [] }[k];
    arrows.forEach(a => a.classList.toggle("on", on.includes(a.dataset.flow)));
    box.dataset.mode = mode;
  }

  function loop(now) {
    const dt = last ? Math.min(0.05, (now - last) / 1000) : 0; last = now;
    const f = step(dt);
    if (ctx) sound(ctx.currentTime);
    show(f);
    raf = running ? requestAnimationFrame(loop) : 0;
  }

  // ---- controls ----
  const bStart = $("ev-start");
  async function setIce(on) {
    if (on && !ice.running) { ice.rpm = 300; ice.target = ice.idle; await ice.start(); }
    if (!on && ice.running) ice.stop();
  }
  bStart.onclick = async () => {
    if (!running) {
      if (!ctx) build();
      await ctx.resume();
      running = true; last = 0; bStart.textContent = T.stop;
      if (mode === "petrol") { ice.drive = true; ice.gear = 1; await setIce(true); }
      raf = requestAnimationFrame(loop);
    } else {
      running = false; pedal = 0; speed = 0; iceOn = false; ice.drive = false; ice.pedal = 0;
      await setIce(false); bStart.textContent = T.start;
      if (ctx) { sound(ctx.currentTime); ctx.suspend(); }
      show({ drive: 0, regen: 0 });
    }
  };
  box.querySelectorAll("[data-car]").forEach(b => b.onclick = async () => {
    mode = b.dataset.car;
    box.querySelectorAll("[data-car]").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
    noteEl.textContent = T.notes[mode];
    speed = 0; iceOn = false; iceRpm = 0;
    ice.drive = mode === "petrol"; ice.gear = mode === "petrol" ? 1 : 0; ice.speed = 0; ice.pedal = 0;
    if (running) await setIce(mode !== "electric");
    show({ drive: 0, regen: 0 });
  });
  const avasBtn = $("ev-avas");
  avasBtn.onclick = () => { avasOn = !avasOn; avasBtn.setAttribute("aria-pressed", String(avasOn)); };
  // Hybrid: the engine model keeps running quietly at idle while "off" would need a restart each time, so it is
  // simply muted below: its volume follows iceOn.
  setInterval(() => { if (ice.master && ice.ctx) ice.master.gain.setTargetAtTime(mode === "petrol" || iceOn ? 0.9 : 0, ice.ctx.currentTime, 0.15); }, 100);

  // Throttle bar, as on the engine pages: press and slide, release to lift off. Keyboard: arrows, or hold Space.
  const gas = $("ev-gas");
  const setPedal = v => {
    pedal = Math.max(0, Math.min(1, v));
    gas.style.setProperty("--p", pedal);
    const pc = Math.round(pedal * 100);
    gas.setAttribute("aria-valuenow", pc); gas.setAttribute("aria-valuetext", pc + " %");
    gas.querySelector(".pedal-pct").textContent = pc + " %";
  };
  const at = e => { const r = gas.getBoundingClientRect(); return (e.clientX - r.left) / r.width; };
  gas.addEventListener("pointerdown", e => { if (!running) return; e.preventDefault(); gas.setPointerCapture(e.pointerId); gas.classList.add("on"); setPedal(at(e)); });
  gas.addEventListener("pointermove", e => { if (gas.hasPointerCapture(e.pointerId)) setPedal(at(e)); });
  const lift = () => { gas.classList.remove("on"); setPedal(0); };
  gas.addEventListener("pointerup", lift); gas.addEventListener("pointercancel", lift); gas.addEventListener("lostpointercapture", lift);
  gas.addEventListener("keydown", e => {
    if (!running) return;
    if (e.key === "ArrowRight" || e.key === "ArrowUp") setPedal(pedal + 0.1);
    else if (e.key === "ArrowLeft" || e.key === "ArrowDown") setPedal(pedal - 0.1);
    else return;
    e.preventDefault();
  });
  let held = false;
  addEventListener("keydown", e => { if (e.code === "Space" && running && e.target === document.body) { e.preventDefault(); if (!held) { held = true; setPedal(0.7); } } });
  addEventListener("keyup", e => { if (e.code === "Space" && held) { held = false; setPedal(0); } });

  noteEl.textContent = T.notes[mode];
  show({ drive: 0, regen: 0 });
  window.__ev = { get speed() { return speed; }, get iceOn() { return iceOn; }, get soc() { return soc; }, ice };   // for the site's own tests
})();
