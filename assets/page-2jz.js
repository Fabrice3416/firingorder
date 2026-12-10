// Firing Order — engine page: drawing, tachometer, live sound, lab. Language from <html lang>.
(function () {
  const LANG = document.documentElement.lang === "en" ? "en" : "fr";
  const T = {
    fr: {
      mats: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Fonte", 6: "Acier forgé", 7: "Acier", 8: "Fonte", 9: "—", 10: "Acier" },
      gloss: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
      partsPage: "pieces.html",
      label: "Moteur en vue éclatée, pièces numérotées",
      stock: "Toyota 2JZ-GTE d'origine",
      modified: "Moteur modifié — ce n'est plus un 2JZ-GTE d'origine",
      hint3d: "Faites glisser (ou flèches du clavier) pour tourner · cliquez une pièce pour l'isoler",
      hint2d: "Vue isométrique",
      locale: "fr-FR", rpm: " tr/min", start: "Démarrer", stop: "Couper",
      names: { aucune: "atmosphérique", simple: "turbo simple", biseq: "biturbo séquentiel", origine: "échappement d'origine", sport: "échappement sport", droit: "échappement droit" },
      setup: (L, t, e) => `Configuration : ${L.label} · ordre d'allumage ${L.order} · ${t} · ${e}`,
    },
    en: {
      mats: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Cast iron", 6: "Forged steel", 7: "Steel", 8: "Cast iron", 9: "—", 10: "Steel" },
      gloss: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" },
      partsPage: "parts.html",
      label: "Engine in exploded view, numbered parts",
      stock: "Stock Toyota 2JZ-GTE",
      modified: "Modified engine — no longer a stock 2JZ-GTE",
      hint3d: "Drag (or use the arrow keys) to rotate · click a part to isolate it",
      hint2d: "Isometric view",
      locale: "en-US", rpm: " rpm", start: "Start", stop: "Stop",
      names: { aucune: "naturally aspirated", simple: "single turbo", biseq: "sequential twin-turbo", origine: "stock exhaust", sport: "sport exhaust", droit: "straight-pipe exhaust" },
      setup: (L, t, e) => `Setup: ${L.label} · firing order ${L.order} · ${t} · ${e}`,
    },
  }[LANG];
  const $ = id => document.getElementById(id);

  // ---- Drawing: a real 3D view, or the flat drawing if the browser can't do it ----
  const host = $("engine");
  const cfg = { cyl: 6, turbo: "biseq", exhaust: "origine" };
  const use3d = window.FiringOrder3D && FiringOrder3D.supported;
  let exploded = true, view;
  const markLegend = id => document.querySelectorAll("#parts li").forEach(li => li.classList.toggle("active", li.dataset.id == id));

  if (use3d) {
    host.innerHTML = `<canvas class="engine3d" tabindex="0" role="img" aria-label="${T.label}"></canvas>`;
    view = FiringOrder3D.create(host.querySelector("canvas"), { cfg, exploded, onSelect: markLegend, onHover: id => markLegend(id) });
    $("b-reset").hidden = false;
    $("b-reset").onclick = () => view.resetView();
  }

  const drawEngine = () => {
    if (use3d) view.setConfig(cfg);
    else {
      host.innerHTML = "";
      view = FiringOrderIso.renderEngine(host, { scale: 7, exploded: true, cfg, label: T.label });
      view.svg.style.height = "100%";
      view.setMode(exploded);
    }
    const names = FiringOrderIso.partNames(cfg, LANG), list = $("parts");
    list.innerHTML = Object.keys(names).map(id =>
      `<li data-id="${id}"><span class="num">${id}</span><a href="${T.partsPage}#${T.gloss[id]}">${names[id]}</a><span class="mat">${T.mats[id]}</span></li>`).join("");
    list.querySelectorAll("li").forEach(li => {
      li.onmouseenter = () => view.highlight(li.dataset.id);
      li.onmouseleave = () => view.highlight(null);
    });
    const stock = cfg.cyl === 6 && cfg.turbo === "biseq" && cfg.exhaust === "origine";
    $("stage-note").textContent = (use3d ? T.hint3d : T.hint2d) + " · " + (stock ? T.stock : T.modified);
  };
  drawEngine();
  const bA = $("b-assembled"), bE = $("b-exploded");
  const setExploded = on => {
    exploded = on;
    use3d ? view.setExploded(on) : view.setMode(on);
    bA.setAttribute("aria-pressed", String(!on)); bE.setAttribute("aria-pressed", String(on));
  };
  bA.onclick = () => setExploded(false);
  bE.onclick = () => setExploded(true);

  // ---- Tachometer: 0–8,000 rpm over 240 degrees, red zone from 6,800 ----
  const MAX = 8000, A0 = -120, A1 = 120, CX = 120, CY = 120;
  const ang = r => A0 + (A1 - A0) * r / MAX;
  const pt = (deg, rad) => [CX + rad * Math.sin(deg * Math.PI / 180), CY - rad * Math.cos(deg * Math.PI / 180)];
  const ticks = $("ticks"), labels = $("labels");
  for (let r = 0; r <= MAX; r += 500) {
    const major = r % 1000 === 0, [x1, y1] = pt(ang(r), 100), [x2, y2] = pt(ang(r), major ? 86 : 93);
    ticks.insertAdjacentHTML("beforeend", `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke-width="${major ? 2 : 1}"/>`);
    if (major) { const [lx, ly] = pt(ang(r), 74); labels.insertAdjacentHTML("beforeend", `<text x="${lx}" y="${ly + 4}">${r / 1000}</text>`); }
  }
  const [rx0, ry0] = pt(ang(6800), 95), [rx1, ry1] = pt(ang(MAX), 95);
  $("redzone").setAttribute("d", `M${rx0} ${ry0} A95 95 0 0 1 ${rx1} ${ry1}`);
  const needle = $("needle"), rpm = $("rpm"), read = $("rpm-read");
  const setNeedle = v => {
    const [x, y] = pt(ang(v), 86);
    needle.setAttribute("x2", x); needle.setAttribute("y2", y);
    read.textContent = (Math.round(v / 10) * 10).toLocaleString(T.locale) + T.rpm;
  };
  setNeedle(0);

  // ---- Sound ----
  const engine = new FiringOrderAudio.EngineAudio();
  const bStart = $("b-start"), bGas = $("b-gas"), targetRead = $("target-read");
  bStart.onclick = async () => {
    if (engine.running) {
      engine.stop(); bStart.textContent = T.start; bGas.disabled = true; rpm.disabled = true;
      let v = engine.rpm; const fall = () => { v = Math.max(0, v - 160); setNeedle(v); if (v > 0 && !engine.running) requestAnimationFrame(fall); }; fall();
      return;
    }
    engine.rpm = 300; // cranking, then settles at idle
    await engine.start();
    bStart.textContent = T.stop; bGas.disabled = false; rpm.disabled = false;
  };
  const gas = on => { if (!engine.running) return; engine.gas = on; bGas.setAttribute("aria-pressed", on ? "true" : "false"); };
  bGas.addEventListener("pointerdown", e => { e.preventDefault(); gas(true); });
  ["pointerup", "pointerleave", "pointercancel"].forEach(ev => bGas.addEventListener(ev, () => gas(false)));
  addEventListener("keydown", e => { if (e.code === "Space" && engine.running && !e.repeat && e.target === document.body) { e.preventDefault(); gas(true); } });
  addEventListener("keyup", e => { if (e.code === "Space") gas(false); });
  rpm.oninput = () => { engine.target = Number(rpm.value); targetRead.textContent = Number(rpm.value).toLocaleString(T.locale) + T.rpm; };

  // Source switches
  document.querySelectorAll(".switch[data-src]").forEach(sw => sw.onclick = () => {
    const on = sw.getAttribute("aria-pressed") !== "true";
    sw.setAttribute("aria-pressed", on); sw.classList.toggle("on", on);
    engine.setEnabled(sw.dataset.src, on);
  });

  // Live oscilloscope per source
  const scopes = [...document.querySelectorAll("canvas[data-scope]")];
  const buf = new Float32Array(1024);
  engine.onTick(e => {
    setNeedle(e.rpm);
    scopes.forEach(c => {
      const a = e.analysers[c.dataset.scope], g = c.getContext("2d"), W = c.width, H = c.height;
      g.clearRect(0, 0, W, H);
      g.strokeStyle = "#bfc4ca"; g.lineWidth = 1; g.beginPath(); g.moveTo(0, H / 2); g.lineTo(W, H / 2); g.stroke();
      if (!a) return;
      a.getFloatTimeDomainData(buf);
      g.strokeStyle = e.enabled[c.dataset.scope] ? "#111316" : "#9aa0a8"; g.lineWidth = 2; g.beginPath();
      const gain = c.dataset.scope === "distribution" || c.dataset.scope === "turbos" ? 6 : 2.2;
      for (let i = 0; i < W; i++) {
        const y = H / 2 - Math.max(-1, Math.min(1, buf[Math.floor(i / W * buf.length)] * gain)) * (H / 2 - 3);
        i ? g.lineTo(i, y) : g.moveTo(i, y);
      }
      g.stroke();
    });
  });

  // ---- Lab ----
  const updateLab = () => {
    const L = FiringOrderAudio.layout(engine.cyl, LANG);
    $("lab-read").textContent = T.setup(L, T.names[engine.turboMode], T.names[engine.exhaustMode]);
  };
  document.querySelectorAll(".seg[data-mod]").forEach(seg => seg.querySelectorAll("button").forEach(b => b.onclick = () => {
    seg.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", "false")); b.setAttribute("aria-pressed", "true");
    const v = b.dataset.v, m = seg.dataset.mod;
    if (m === "cyl") { engine.setCylinders(Number(v)); cfg.cyl = Number(v); }
    if (m === "turbo") { engine.setTurbo(v); cfg.turbo = v; }
    if (m === "exhaust") { engine.setExhaust(v); cfg.exhaust = v; }
    updateLab(); drawEngine();
  }));
})();
