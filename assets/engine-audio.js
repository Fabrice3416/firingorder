// Firing Order — engine sound synthesised live in the browser (Web Audio, no samples).
// Five sources, each on its own gain and analyser:
//   combustion pulses (worklet, firing order + per-cylinder character)
//   valvetrain ticks (worklet, two valve events per cylinder per cycle)
//   intake (filtered noise following throttle and rpm)
//   turbos (whistle + air, spool lag, blow-off when the throttle closes)
//   exhaust (the combustion pulses through a resonant pipe model)
(function () {
  // ---- Worklet: runs on the audio thread -------------------------------------------------
  // The worklet lives in its own file, next to this script.
  const WORKLET_URL = new URL("engine-worklet.js?v=dbb74f7b", document.currentScript.src).href;

  // ---- Engine layouts ---------------------------------------------------------------------
  // fires: crank angle (0–720°) of each combustion, in firing order.
  // amp/tau: per-cylinder loudness and pulse length, which gives each layout its character.
  // cyl: 4, 6 or 8 cylinders, or "r2" / "r3" / "r4" for a rotary with that many rotors.
  function layout(cyl, lang) {
    const en = lang === "en";
    if (typeof cyl === "string" && cyl[0] === "r") {
      // Wankel rotary: each rotor fires once per turn of the eccentric shaft, so n rotors give
      // 2n combustions per 720 degrees. No valves at all. Sharp, raspy pulses and a lumpy idle.
      const n = Number(cyl.slice(1));
      const seq = []; for (let k = 0; k < 2 * n; k++) seq.push(k % n + 1);
      return { label: en ? `${n}-rotor rotary` : `rotatif ${n} rotors`, order: seq.slice(0, n).map(r => "R" + r).join("-"),
        fires: seq.map((_, k) => k * 720 / (2 * n)), amp: seq.map(r => (r % 2 ? 1 : 0.94)), tau: seq.map(() => 0.62),
        rasp: 0.55, lope: 0.5, valves: false };
    }
    if (cyl === "b4" || cyl === "b4e") {
      // Flat-four boxer, firing order 1-3-2-4 (1 and 3 on one bank, 2 and 4 on the other).
      // With unequal-length headers the pulses reach the collector unevenly: the famous boxer rumble.
      const uneq = cyl === "b4";
      return { label: en ? `flat-4 boxer, ${uneq ? "unequal" : "equal"}-length headers` : `4 à plat (boxer), collecteur ${uneq ? "inégal" : "égal"}`, order: "1-3-2-4",
        fires: uneq ? [0, 166, 360, 552] : [0, 180, 360, 540],
        amp: uneq ? [1.05, 0.74, 1.1, 0.8] : [1, 0.97, 1, 0.97],
        tau: uneq ? [0.95, 1.35, 0.9, 1.4] : [1.05, 1.05, 1.05, 1.05], lope: uneq ? 0.25 : 0 };
    }
    if (cyl === "b4a") {
      // Air-cooled flat-four (Volkswagen Beetle), 1-4-3-2: evenly spaced, one combustion every half turn. Short,
      // thin-walled exhaust and no water jacket to damp it: a dry, chattering beat. The cooling fan adds its own rush.
      return { label: en ? "air-cooled flat-4" : "4 à plat refroidi par air", order: "1-4-3-2",
        fires: [0, 180, 360, 540], amp: [1, 0.9, 1.02, 0.92], tau: [1.15, 1.25, 1.15, 1.25], rasp: 0.42, lope: 0.14, fan: true };
    }
    if (cyl === "b6") {
      // Flat-six (Porsche): evenly spaced, the two banks taking turns. Each bank is a three-cylinder
      // with its own headers; the slight difference between them gives the raspy flat-six note.
      // No Porsche document read gives the numbered firing order, so the page doesn't show one;
      // phaseOrder drives the animation: opposite pistons (1-4, 2-5, 3-6) move out together.
      return { label: en ? "flat-6 boxer" : "6 à plat (boxer)", order: en ? "one combustion every third of a turn" : "une explosion tous les tiers de tour", phaseOrder: "1-6-2-4-3-5",
        fires: [0, 120, 240, 360, 480, 600], amp: [1, 0.86, 1, 0.86, 1, 0.86], tau: [0.74, 0.9, 0.74, 0.9, 0.74, 0.9], rasp: 0.32 };
    }
    if (cyl === "d4") {
      // Inline-4 diesel: compression ignition. No spark: the injected fuel lights on its own after a
      // short delay and burns all at once, hence the metallic clatter (clatter) on top of the beat.
      return { label: en ? "inline-4 diesel" : "4 en ligne diesel", order: "1-3-4-2",
        fires: [0, 180, 360, 540], amp: [1, 0.95, 1, 0.96], tau: [0.8, 0.8, 0.8, 0.8], rasp: 0.4, clatter: 1 };
    }
    if (cyl === 3) {
      // Inline-3: evenly spaced but only three beats per cycle, one every 240 degrees, so the pulses
      // stand apart: a deep, off-beat thrum low down that smooths into a growl.
      return { label: en ? "inline-3" : "3 en ligne", order: en ? "one combustion every two thirds of a turn" : "une explosion tous les deux tiers de tour", phaseOrder: "1-2-3",
        fires: [0, 240, 480], amp: [1.05, 0.95, 1], tau: [1.25, 1.25, 1.25], rasp: 0.26, lope: 0.12 };
    }
    if (cyl === 5) {
      // Inline-5 (Audi), 1-2-4-5-3: one combustion every 144 degrees. The order hops between neighbouring and
      // distant cylinders (1-2 and 4-5 side by side, 2-4, 5-3 and 3-1 further apart), so the pulses reach the collector with a
      // repeating, slightly uneven pattern: the off-beat warble between a four's buzz and a six's hum.
      return { label: en ? "inline-5" : "5 en ligne", order: "1-2-4-5-3",
        fires: [0, 144, 288, 432, 576], amp: [1.08, 0.84, 1.04, 0.86, 0.98], tau: [0.95, 1.2, 0.95, 1.2, 1.05], rasp: 0.34, lope: 0.06 };
    }
    if (cyl === 4) {
      return { label: en ? "inline-4" : "4 en ligne", order: "1-3-4-2",
        fires: [0, 180, 360, 540], amp: [1, 0.94, 1, 0.97], tau: [1.1, 1.1, 1.1, 1.1] };
    }
    if (cyl === "v8f") {
      // Flat-plane V8 (Ferrari F136): the crank throws sit at 0 and 180 degrees, like two inline-4s
      // on one crank. Firing alternates evenly between the banks, so each exhaust bank gets a steady
      // pulse every 180 degrees: no burble, a sharp, high-pitched howl. Ferrari publishes no firing
      // order, so the page only says it alternates; phaseOrder is a valid flat-plane sequence in the
      // 3D model's numbering (odd cylinders on one bank, even on the other), used for the animation.
      return { label: en ? "flat-plane V8" : "V8 à vilebrequin plat", order: en ? "alternating from bank to bank" : "alterné d'une rangée à l'autre", phaseOrder: "2-1-6-5-8-7-4-3",
        fires: [0, 90, 180, 270, 360, 450, 540, 630],
        amp: [1, 0.97, 1, 0.97, 1, 0.97, 1, 0.97], tau: [0.72, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72], rasp: 0.3 };
    }
    if (cyl === "v6") {
      // 60-degree V6 (Nissan VR38DETT, firing order from the owner's manual): one combustion every 120 degrees, the banks taking turns. Each bank is a
      // three-cylinder with its own exhaust, so the note is rougher and deeper than an inline-6's.
      return { label: "V6", order: "1-2-3-4-5-6",
        fires: [0, 120, 240, 360, 480, 600], amp: [1.02, 0.82, 1.02, 0.82, 1.02, 0.82], tau: [1.0, 1.2, 1.0, 1.2, 1.0, 1.2], rasp: 0.22 };
    }
    if (cyl === "w16") {
      // W16 (Bugatti): two narrow-angle V8s on one crank, sixteen combustions every two turns, one every
      // 45 degrees. The pulses overlap: a deep, continuous roar rather than separate beats.
      // Order printed by MOTOR magazine (Australia); it fits the crank: cylinders n and n+8 share a pin and fire
      // 90 degrees apart. 1-8 is one bank, 9-16 the other, so each side beats unevenly (the growl).
      const order = [1, 14, 9, 4, 7, 12, 15, 6, 13, 8, 3, 16, 11, 2, 5, 10];
      return { label: "W16", order: order.join("-"),
        fires: order.map((_, k) => k * 45), amp: order.map(c => c > 8 ? 0.62 : 0.92), tau: order.map(c => c > 8 ? 1.3 : 0.95), rasp: 0.26 };
    }
    if (cyl === 10) {
      // 72-degree V10 (Lexus LFA): ten evenly spaced combustions, one every 72 degrees, the banks taking
      // turns. Short, close pulses make a very high, pure note. phaseOrder is a valid even sequence in the
      // 3D model's numbering (odd cylinders on one bank, even on the other), used for the animation only.
      return { label: "V10", order: en ? "one combustion every fifth of a turn" : "une explosion tous les cinquièmes de tour", phaseOrder: "1-2-3-4-7-8-9-10-5-6",
        fires: Array.from({ length: 10 }, (_, k) => k * 72), amp: Array(10).fill(0.92), tau: Array(10).fill(0.6), rasp: 0.24 };
    }
    if (cyl === 8) {
      // Cross-plane V8, 1-8-7-2-6-5-4-3. Odd cylinders on the left bank, even on the right:
      // the banks fire L R L R R L R L, an uneven pattern per pipe that makes the burble.
      const order = [1, 8, 7, 2, 6, 5, 4, 3];
      return { label: en ? "cross-plane V8" : "V8 cross-plane", order: order.join("-"),
        fires: order.map((_, k) => k * 90),
        amp: order.map(c => (c % 2 ? 0.82 : 1.05)),
        tau: order.map(c => (c % 2 ? 1.45 : 1.0)) };
    }
    return { label: en ? "inline-6" : "6 en ligne", order: "1-5-3-6-2-4",
      fires: [0, 120, 240, 360, 480, 600], amp: [1, 0.97, 1, 0.98, 1, 0.96], tau: [0.85, 0.85, 0.85, 0.85, 0.85, 0.85] };
  }

  const EXHAUST = {
    origine: { cut: 1400, peak: 190, q: 1.4, gain: 6, drive: 1.5, level: 0.55 },
    sport:   { cut: 2600, peak: 150, q: 3.0, gain: 10, drive: 2.6, level: 0.6 },
    droit:   { cut: 5200, peak: 120, q: 5.0, gain: 12, drive: 3.4, level: 0.5 },
  };
  const TURBO = {
    aucune: null,
    simple: { spoolFrom: 3200, spoolSpan: 2200, lag: 0.7, pitch: [1800, 7200], units: 1 },
    // Very small petrol turbo (Ford 1.0 EcoBoost): little inertia, boost from low revs, a high whistle.
    petit:  { spoolFrom: 1100, spoolSpan: 900, lag: 0.3, pitch: [2800, 9000], units: 1 },
    // Mid-size petrol turbo tuned for early torque (Audi 2.5 TFSI: full torque from 1,700 rpm).
    moyen:  { spoolFrom: 1300, spoolSpan: 1300, lag: 0.45, pitch: [2000, 7600], units: 1 },
    // Small diesel turbo (variable geometry on many TDIs): boost from low revs, a softer whistle.
    vnt:    { spoolFrom: 1300, spoolSpan: 1400, lag: 0.45, pitch: [1500, 6000], units: 1 },
    biseq:  { spoolFrom: 1600, spoolSpan: 2400, lag: 0.35, pitch: [2400, 8400], units: 2, second: 4000 },
    // Belt-driven supercharger: boost is immediate and its whine is tied to engine speed, not to boost.
    compresseur: { sc: true, lag: 0.05, units: 1 },
    // Parallel twin-turbo (Nissan RB26DETT): two identical turbos that spool together.
    bi:     { spoolFrom: 2800, spoolSpan: 2400, lag: 0.45, pitch: [2400, 8200], units: 2, parallel: true },
    // Four identical turbos blowing together (Bugatti Veyron).
    quad:   { spoolFrom: 1300, spoolSpan: 1400, lag: 0.6, pitch: [1700, 6400], units: 2, parallel: true },
    // Two turbos at first, then the other two join in (Bugatti Chiron).
    quadseq: { spoolFrom: 1200, spoolSpan: 900, lag: 0.4, pitch: [1600, 6200], units: 2, second: 3800 },
  };

  function makeNoise(ctx) {
    const b = ctx.createBuffer(1, ctx.sampleRate * 2, ctx.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.start();
    return s;
  }
  function shaper(ctx, drive) {
    const w = ctx.createWaveShaper(), n = 1024, c = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; c[i] = Math.tanh(x * drive) / Math.tanh(drive); }
    w.curve = c; return w;
  }

  // 6-speed gearbox ratios (a typical sports car spread)
  const GEARS = [3.3, 2.1, 1.5, 1.15, 0.92, 0.76];

  class EngineAudio {
    constructor() {
      this.ctx = null; this.running = false;
      this.rpm = 850; this.target = 850; this.idle = 850; this.redline = 6800; this.limiter = 7000;
      this.throttle = 0; this.pedal = 0; this.gas = false;
      this.quick = 1;                                      // how fast it revs in neutral (1 = normal inertia)
      this.drive = false; this.gear = 0; this.speed = 0; this.shiftT = 0; this.shiftTo = 0; // driving with a 6-speed automatic
      this.boost = 0; this.boost2 = 0; this.cut = false; // (turbo boost and limiter state)
      this.cyl = 6; this.turboMode = "biseq"; this.exhaustMode = "origine";
      this.faults = {};
      this.enabled = { explosions: true, admission: true, distribution: false, turbos: true, echappement: true };
      this.analysers = {};
      this.listeners = [];
    }
    onTick(fn) { this.listeners.push(fn); }

    async start() {
      if (!this.ctx) await this.build();
      await this.ctx.resume();
      this.running = true;
      this.master.gain.setTargetAtTime(0.9, this.ctx.currentTime, 0.15);
      if (!this.looping) { this.looping = true; this.last = 0; this.loop(); }
    }
    stop() {
      if (!this.ctx) return;
      this.running = false;
      this.master.gain.setTargetAtTime(0, this.ctx.currentTime, 0.12);
      setTimeout(() => { if (!this.running) this.ctx.suspend(); }, 600);
    }

    async build() {
      const ctx = this.ctx = new (window.AudioContext || window.webkitAudioContext)();
      await ctx.audioWorklet.addModule(WORKLET_URL);
      this.core = new AudioWorkletNode(ctx, "engine-core", { numberOfInputs: 0, numberOfOutputs: 3, outputChannelCount: [1, 1, 1] });

      this.master = ctx.createGain(); this.master.gain.value = 0;
      const comp = ctx.createDynamicsCompressor();
      comp.threshold.value = -14; comp.ratio.value = 6; comp.attack.value = 0.003; comp.release.value = 0.15;
      this.master.connect(comp).connect(ctx.destination);

      const bus = name => {
        const g = ctx.createGain(), a = ctx.createAnalyser();
        a.fftSize = 1024; g.connect(a); a.connect(this.master);
        this.analysers[name] = a; return g;
      };

      // Pressure pulses are one-sided: remove the DC offset before anything else.
      const dc = ctx.createBiquadFilter(); dc.type = "highpass"; dc.frequency.value = 28; dc.Q.value = 0.7;
      this.core.connect(dc, 0);

      // A — combustion, heard close to the block (dry, low-passed)
      this.gExplosions = bus("explosions");
      const blockLp = ctx.createBiquadFilter(); blockLp.type = "lowpass"; blockLp.frequency.value = 900;
      dc.connect(blockLp).connect(this.gExplosions);
      // Diesel clatter: its own path, so the block filter doesn't swallow it (heard with the explosions).
      const clatHp = ctx.createBiquadFilter(); clatHp.type = "highpass"; clatHp.frequency.value = 1200;
      this.core.connect(clatHp, 2).connect(this.gExplosions);

      // C — valvetrain ticks
      this.gDistribution = bus("distribution");
      const valveHp = ctx.createBiquadFilter(); valveHp.type = "highpass"; valveHp.frequency.value = 2200;
      this.core.connect(valveHp, 1).connect(this.gDistribution);

      // E — exhaust: same pulses through drive + pipe resonance + muffler
      this.gExhaust = bus("echappement");
      this.exDrive = shaper(ctx, 1.5);
      this.exPeak = ctx.createBiquadFilter(); this.exPeak.type = "peaking";
      this.exLp = ctx.createBiquadFilter(); this.exLp.type = "lowpass";
      this.exLevel = ctx.createGain();
      dc.connect(this.exDrive); this.exDrive.connect(this.exPeak).connect(this.exLp).connect(this.exLevel).connect(this.gExhaust);

      // B — intake: noise through a moving band-pass
      this.gIntake = bus("admission");
      this.inBp = ctx.createBiquadFilter(); this.inBp.type = "bandpass"; this.inBp.Q.value = 1.2;
      this.inLevel = ctx.createGain(); this.inLevel.gain.value = 0;
      makeNoise(ctx).connect(this.inBp).connect(this.inLevel).connect(this.gIntake);

      // Cooling fan of an air-cooled engine: a rush of air whose pitch follows the revs (heard with the intake).
      this.fanBp = ctx.createBiquadFilter(); this.fanBp.type = "bandpass"; this.fanBp.Q.value = 2.2;
      this.fanLevel = ctx.createGain(); this.fanLevel.gain.value = 0;
      makeNoise(ctx).connect(this.fanBp).connect(this.fanLevel).connect(this.gIntake);

      // D — turbos: two whistles + air, and a blow-off valve
      this.gTurbo = bus("turbos");
      this.whistles = [0, 1].map(() => {
        const o = ctx.createOscillator(), g = ctx.createGain();
        o.type = "sine"; g.gain.value = 0; o.connect(g).connect(this.gTurbo); o.start();
        const bp = ctx.createBiquadFilter(); bp.type = "bandpass"; bp.Q.value = 14;
        const ga = ctx.createGain(); ga.gain.value = 0;
        makeNoise(ctx).connect(bp).connect(ga).connect(this.gTurbo);
        return { o, g, bp, ga };
      });
      this.bov = ctx.createGain(); this.bov.gain.value = 0;
      const bovBp = ctx.createBiquadFilter(); bovBp.type = "bandpass"; bovBp.frequency.value = 2600; bovBp.Q.value = 0.9;
      makeNoise(ctx).connect(bovBp).connect(this.bov).connect(this.gTurbo);

      // Fault noises, on their own bus
      const faultBus = ctx.createGain(); faultBus.connect(this.master);
      const noisy = (type, freq, q) => {
        const bp = ctx.createBiquadFilter(); bp.type = type; bp.frequency.value = freq; bp.Q.value = q;
        const g = ctx.createGain(); g.gain.value = 0; makeNoise(ctx).connect(bp).connect(g).connect(faultBus); return { bp, g };
      };
      const tone = type => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type; g.gain.value = 0; o.connect(g).connect(faultBus); o.start(); return { o, g }; };
      this.fx = {
        squeal: tone("sawtooth"),
        rattle: noisy("bandpass", 1100, 3),
        hiss: noisy("bandpass", 4200, 1.5),
        whine: tone("sine"),
        tyres: noisy("bandpass", 1000, 7),                // rear tyres sliding (drift mode)
      };
      const sqf = ctx.createBiquadFilter(); sqf.type = "bandpass"; sqf.frequency.value = 3000; sqf.Q.value = 6;
      this.fx.squeal.g.disconnect(); this.fx.squeal.g.connect(sqf).connect(faultBus);
      const leakHp = ctx.createBiquadFilter(); leakHp.type = "highpass"; leakHp.frequency.value = 1400;
      this.fx.leak = ctx.createGain(); this.fx.leak.gain.value = 0;
      dc.connect(leakHp).connect(this.fx.leak).connect(faultBus);

      this.setCylinders(this.cyl); this.setExhaust(this.exhaustMode); this.applyEnabled();
    }

    setCylinders(n) {
      this.cyl = n;
      const L = layout(n);
      // two valve closures per cylinder per 720° cycle
      const valves = [];
      if (L.valves !== false) L.fires.forEach(a => { valves.push((a + 250) % 720, (a + 470) % 720); });
      this.fanOn = !!L.fan;
      this.layoutMsg = { fires: L.fires, amp: L.amp, tau: L.tau, valves, rasp: L.rasp, lope: L.lope, clatter: L.clatter || 0 };
      this.postCfg();
      return L;
    }
    postCfg() {
      if (this.core && this.layoutMsg) this.core.port.postMessage({ ...this.layoutMsg, faults: this.faults });
    }
    // Simulated faults, used by the parts page to let people hear what a broken part sounds like.
    // { miss:{k,p}, weak:{k,f}, knock, tick, squeal, rattle, hiss, whine, exhaustLeak, noBoost }
    setFaults(f) { this.faults = f || {}; this.postCfg(); }
    setExhaust(mode) {
      this.exhaustMode = mode;
      if (!this.ctx) return;
      const e = EXHAUST[mode], t = this.ctx.currentTime;
      this.exLp.frequency.setTargetAtTime(e.cut, t, 0.05);
      this.exPeak.frequency.setTargetAtTime(e.peak, t, 0.05);
      this.exPeak.Q.setTargetAtTime(e.q, t, 0.05);
      this.exPeak.gain.setTargetAtTime(e.gain, t, 0.05);
      this.exLevel.gain.setTargetAtTime(e.level, t, 0.05);
      const s = shaper(this.ctx, e.drive); this.exDrive.curve = s.curve;
    }
    setTurbo(mode) { this.turboMode = mode; }
    setAls(on) { this.als = !!on; }
    setItb(on) { this.itb = !!on; }
    // VTEC (Honda): above `at` rpm the engine switches to a wilder cam profile. null = no VTEC.
    setVtec(v) { this.vtec = v || null; if (!v) this.vtecOn = false; }
    setEnabled(name, on) { this.enabled[name] = on; this.applyEnabled(); }
    applyEnabled() {
      if (!this.ctx) return;
      const t = this.ctx.currentTime, e = this.enabled;
      this.gExplosions.gain.setTargetAtTime(e.explosions ? 0.9 : 0, t, 0.05);
      this.gIntake.gain.setTargetAtTime(e.admission ? 1 : 0, t, 0.05);
      this.gDistribution.gain.setTargetAtTime(e.distribution ? 1 : 0, t, 0.05);
      this.gTurbo.gain.setTargetAtTime(e.turbos ? 1 : 0, t, 0.05);
      this.gExhaust.gain.setTargetAtTime(e.echappement ? 1 : 0, t, 0.05);
    }

    // Control loop: rpm inertia, throttle, boost, rev limiter, blow-off.
    loop() {
      if (!this.running) { this.looping = false; return; }
      const now = performance.now(), dt = Math.min(0.05, ((now - (this.last || now)) / 1000)); this.last = now;
      // Throttle pedal (0 to 1). `gas` is a full-throttle shortcut kept for the parts page demos;
      // `target` is a hand throttle that holds a minimum opening for a steady speed (in neutral).
      const top = this.limiter + 400, idle = this.idle;
      const openFor = r => Math.pow(Math.max(0, Math.min(1, (r - idle) / (top - idle))), 1 / 0.8);
      const hand = !this.drive && this.target > idle ? openFor(this.target) : 0;
      let pedal = Math.max(this.gas ? 1 : this.pedal, hand);
      if (this.drive && this.shiftT > 0) pedal = 0;                         // gear change: throttle shut for a moment
      const closing = pedal < this.throttle - 0.3;
      this.throttle += (pedal - this.throttle) * Math.min(1, dt * (pedal < this.throttle ? 25 : 12));
      const plate = this.throttle;
      const Tm = TURBO[this.turboMode], turbo = Tm && !Tm.sc;
      const push = turbo ? 0.5 + 0.5 * Math.min(1, this.boost + this.boost2 * 0.5) : 1; // lag until boost builds

      if (!this.drive) {
        // In neutral: each opening settles at a speed; the engine's own inertia and engine braking.
        this.gear = 0; this.speed = 0;
        const steady = idle + (top - idle) * Math.pow(plate, 0.8);
        if (this.rpm < steady) {
          const acc = this.quick * (1400 + 4600 * plate) * push * Math.max(0.15, Math.min(1, (steady - this.rpm) / 900));
          this.rpm = Math.min(steady, this.rpm + acc * dt);
        } else {
          const brake = Math.sqrt(this.quick) * (700 + 0.5 * this.rpm) * (1 - 0.75 * plate) * Math.max(0.45, Math.min(1, (this.rpm - steady) / 500));
          this.rpm = Math.max(steady, this.rpm - brake * dt);
        }
      } else if (this.drift) {
        // Drifting: second gear, rear wheels spinning. The engine is freed from the car's mass, so the revs follow
        // the throttle quickly; a clutch kick every couple of seconds throws them up, then the tyres pull them down.
        this.gear = 2; this.shiftT = 0;
        const full = this.limiter - 250, hold = 2600 + (full - 2600) * Math.pow(plate, 0.7);
        this.kickIn = (this.kickIn || 0) - dt;
        if (plate < 0.35) this.kickIn = 0.9;
        else if (this.kickIn <= 0) { this.kickIn = 1.5 + 1.3 * Math.random(); this.rpm = Math.min(this.limiter, this.rpm + 900); }
        const want = plate < 0.05 ? idle : hold - 450 * plate * (1 + Math.sin(now / 310));
        this.rpm += (want - this.rpm) * Math.min(1, dt * (want > this.rpm ? 3.2 * push : 2));
        this.slide = Math.max(0, Math.min(1, (plate - 0.25) * 2)) * Math.max(0, Math.min(1, (this.rpm - 3000) / 1500));
        this.speed += (62 * (plate > 0.05 ? 1 : 0) - this.speed) * Math.min(1, dt * 0.8);
      } else {
        // Driving: the car's mass is behind the gearbox, so each higher gear pulls the revs up more slowly.
        const R = GEARS, C = 0.0283;                                     // km/h per (rpm / ratio)
        if (!this.gear) this.gear = 1;
        const g = this.gear, ratio = R[g - 1];
        const shiftAt = this.redline - 100;
        if (this.shiftT > 0) {
          this.shiftT -= dt;                                               // revs fall to the next gear's speed
          this.rpm += (this.shiftTo - this.rpm) * Math.min(1, dt * 14);
        } else {
          const speedFrac = (this.rpm / ratio * C) / 260;
          const drive = plate * push;
          const resist = 0.05 + 0.25 * speedFrac * speedFrac + 0.45 * (1 - plate) * Math.min(1, this.rpm / 3000);
          const k = 2600 * Math.pow(ratio / R[0], 1.7);
          this.rpm += k * (drive - resist) * dt;
          if (g === 1 && this.rpm < idle + 150 && plate < 0.05) this.rpm = Math.max(this.rpm, idle); // stopped, clutch in
          this.rpm = Math.max(idle, this.rpm);
          if (this.rpm >= shiftAt && plate > 0.5 && g < R.length) {        // upshift
            this.shiftT = 0.32; this.shiftTo = this.rpm * R[g] / ratio; this.gear = g + 1;
          } else if (g > 1 && plate < 0.3 && this.rpm < 1700) {             // coasting: downshift
            this.gear = g - 1; this.rpm = Math.min(this.redline - 600, this.rpm * R[g - 2] / ratio);
          } else if (g > 1 && plate > 0.85 && this.rpm < 3600 && this.rpm * R[g - 2] / ratio < this.redline - 900) { // kick-down
            this.gear = g - 1; this.rpm = this.rpm * R[g - 2] / ratio;
          }
        }
        this.speed = this.rpm <= idle + 1 && this.gear === 1 && plate < 0.05 ? 0 : this.rpm / R[this.gear - 1] * C;
      }
      if (!this.drift || !this.drive) this.slide = 0;
      this.cut = this.rpm >= this.limiter;
      if (this.cut) this.rpm = this.limiter - 120 * Math.random(); // bounce on the limiter

      // turbo spool
      const T = TURBO[this.turboMode];
      let b1 = 0, b2 = 0;
      if (T && T.sc) {
        b1 = this.throttle * Math.min(1, 0.35 + this.rpm / 6000);
        if (this.faults.noBoost) b1 = Math.min(b1, 0.15);
      } else if (T) {
        const spool = Math.max(0, Math.min(1, (this.rpm - T.spoolFrom) / T.spoolSpan)) * this.throttle;
        b1 = this.faults.noBoost ? Math.min(spool, 0.15) : spool;
        b2 = T.parallel ? b1 : T.units === 2 ? Math.max(0, Math.min(1, (this.rpm - T.second) / 1200)) * this.throttle : 0;
      }
      // Anti-lag (rally cars): throttle closed, the mixture burns in the exhaust manifold. Bangs, and the turbo keeps spinning.
      const als = this.als && T && !T.sc && this.rpm > 2400;
      if (als && this.throttle < 0.3) {
        b1 = Math.max(b1, 0.7 * Math.min(1, this.rpm / 4500)); if (T.units === 2) b2 = Math.max(b2, b1);
        if (Math.random() < dt * 20) this.core.port.postMessage({ bang: 1.6 + 2.4 * Math.random() });
      }
      const k = T ? Math.min(1, dt / T.lag) : 1;
      if (closing && !als && this.boost > 0.35 && T && !T.sc) this.blowOff(this.boost);
      this.boost += (b1 - this.boost) * (closing && !als ? 1 : k);
      this.boost2 += (b2 - this.boost2) * (closing && !als ? 1 : k);

      const t = this.ctx.currentTime, r = this.rpm;
      this.core.parameters.get("rpm").setTargetAtTime(r, t, 0.02);
      this.core.parameters.get("load").setTargetAtTime(Math.min(1, this.throttle * 0.8 + this.boost * 0.4), t, 0.03);
      this.core.parameters.get("cut").setValueAtTime(this.cut ? 1 : 0, t);
      // VTEC: switch to the high-lift cam above the crossover (small hysteresis so it doesn't flicker).
      if (this.vtec && !this.faults.noVtec) {
        if (!this.vtecOn && r > this.vtec.at) this.vtecOn = true;
        else if (this.vtecOn && r < this.vtec.at - 200) this.vtecOn = false;
      } else this.vtecOn = false;
      const hi = this.vtecOn ? 1 : 0;
      const E = EXHAUST[this.exhaustMode];
      this.exLp.frequency.setTargetAtTime(E.cut + 1600 * hi, t, 0.04);
      this.exLevel.gain.setTargetAtTime(E.level * (1 + 0.35 * hi), t, 0.04);
      // Individual throttle bodies (one per cylinder) make the intake sharper and louder.
      const itb = this.itb ? 1 : 0;
      this.inBp.frequency.setTargetAtTime(220 + r * (0.12 + 0.06 * itb) + this.throttle * 500 + 700 * hi, t, 0.03);
      this.inBp.Q.setTargetAtTime(1.2 + 1.6 * itb + 1.4 * hi, t, 0.05);
      this.inLevel.gain.setTargetAtTime((0.02 + 0.22 * this.throttle * (0.3 + r / 7000)) * (1 + 0.9 * itb) * (1 + 1.1 * hi), t, 0.03);
      this.fanBp.frequency.setTargetAtTime(300 + r * 0.32, t, 0.05);
      this.fanLevel.gain.setTargetAtTime(this.fanOn ? 0.05 + 0.2 * Math.min(1, r / 4500) : 0, t, 0.08);
      const P = T && T.pitch ? T.pitch : [0, 0];
      [this.boost, this.boost2].forEach((b, i) => {
        const w = this.whistles[i];
        if (T && T.sc) {
          // supercharger whine: pitch follows the crank through the belt, heard even off boost
          const on = i === 0 ? 1 : 0, f = 380 + r * 0.85;
          w.o.frequency.setTargetAtTime(f, t, 0.03);
          w.bp.frequency.setTargetAtTime(f * 0.5, t, 0.03);
          w.g.gain.setTargetAtTime(on * (0.012 + 0.04 * (0.3 + b) * Math.min(1, r / 3000)), t, 0.04);
          w.ga.gain.setTargetAtTime(on * b * 0.12, t, 0.04);
          return;
        }
        const f = P[0] + (P[1] - P[0]) * b * (0.6 + 0.4 * r / 7000) * (i ? 1.18 : 1);
        w.o.frequency.setTargetAtTime(Math.max(200, f), t, 0.05);
        w.bp.frequency.setTargetAtTime(Math.max(200, f * 0.5), t, 0.05);
        w.g.gain.setTargetAtTime(b * 0.035, t, 0.05);
        w.ga.gain.setTargetAtTime(b * 0.35, t, 0.05);
      });

      // fault noises
      const F = this.faults, fx = this.fx;
      fx.squeal.o.frequency.setTargetAtTime(2600 + r * 0.25 + 120 * Math.sin(now / 90), t, 0.02);
      fx.squeal.g.gain.setTargetAtTime((F.squeal || 0) * 0.12 * (0.6 + 0.4 * Math.abs(Math.sin(now / 400))), t, 0.03);
      fx.rattle.g.gain.setTargetAtTime(F.rattle && Math.random() < 0.55 ? F.rattle * 0.5 * (1.4 - r / 7000) : 0, t, 0.004);
      const sl = this.slide || 0;
      fx.tyres.bp.frequency.setTargetAtTime(820 + 420 * sl + 130 * Math.sin(now / 170) + 60 * Math.sin(now / 47), t, 0.03);
      fx.tyres.g.gain.setTargetAtTime(sl * (0.5 + 0.15 * Math.sin(now / 230)), t, 0.06);
      fx.hiss.g.gain.setTargetAtTime((F.hiss || 0) * 0.25 * (0.4 + this.throttle + this.boost), t, 0.05);
      fx.whine.o.frequency.setTargetAtTime(3800 + this.boost * 5200 + 40 * Math.sin(now / 50), t, 0.05);
      fx.whine.g.gain.setTargetAtTime((F.whine || 0) * 0.06 * (0.25 + this.boost), t, 0.05);
      fx.leak.gain.setTargetAtTime((F.exhaustLeak || 0) * 1.2, t, 0.05);

      if (!document.hidden) this.listeners.forEach(fn => fn(this));
      // Keep the engine responsive even when the tab is in the background (no rAF there).
      if (document.hidden) setTimeout(() => this.loop(), 30);
      else requestAnimationFrame(() => this.loop());
    }
    blowOff(amount) {
      const t = this.ctx.currentTime, g = this.bov.gain;
      g.cancelScheduledValues(t); g.setValueAtTime(0, t);
      g.linearRampToValueAtTime(0.5 * amount, t + 0.02);
      g.setTargetAtTime(0, t + 0.05, 0.14);
    }
  }

  window.FiringOrderAudio = { EngineAudio, layout };
})();
