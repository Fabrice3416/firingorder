// Firing Order — parts page: play each part healthy, then failing.
(function () {
  // rpm = steady speed; rev = blip the throttle; valves = include the valvetrain source.
  const SOUNDS = {
    piston:          { rpm: 1000, valves: true, fault: { knock: 0.22, tick: 2 } },
    segments:        { rpm: 900, fault: { weak: { k: 2, f: 0.3 } } },
    bielle:          { rpm: 1800, rev: true, fault: { knock: 0.75 } },
    vilebrequin:     { rpm: 1500, rev: true, fault: { knock: 0.5, rattle: 0.15 } },
    volant:          { rpm: 850, fault: { rattle: 0.6 } },
    carter:          { rpm: 1300, valves: true, fault: { tick: 4, knock: 0.3 } },
    culasse:         { rpm: 1000, fault: { miss: { k: 3, p: 0.4 } } },
    "joint-culasse": { rpm: 900, fault: { miss: { k: 1, p: 0.55 }, hiss: 0.25 } },
    soupapes:        { rpm: 1500, valves: true, fault: { tick: 5 } },
    "arbre-a-cames": { rpm: 1200, valves: true, fault: { tick: 3, miss: { k: 4, p: 0.3 } } },
    distribution:    { rpm: 1400, rev: true, fault: { squeal: 1 } },
    bougie:          { rpm: 850, fault: { miss: { k: 2, p: 0.85 } } },
    bobine:          { rpm: 1200, rev: true, fault: { miss: { k: 5, p: 0.9 } } },
    injecteur:       { rpm: 900, fault: { weak: { k: 0, f: 0.45 }, miss: { k: 0, p: 0.25 } } },
    admission:       { rpm: 950, fault: { hiss: 0.9 } },
    collecteur:      { rpm: 1000, fault: { exhaustLeak: 0.8 } },
    turbo:           { rpm: 2000, rev: true, fault: { whine: 1, noBoost: true } },
    // Inline six with individual throttles and parallel twin-turbo (Nissan RB26DETT)
    "papillons-individuels": { cyl: 6, turbo: "bi", itb: true, rpm: 1100, rev: true, fault: { weak: { k: 3, f: 0.45 }, miss: { k: 3, p: 0.2 }, hiss: 0.35 } },
    // Flat-four boxer with unequal-length headers (Subaru EJ20)
    "collecteur-inegal": { cyl: "b4", turbo: "simple", rpm: 1100, rev: true, fault: { exhaustLeak: 0.9, hiss: 0.2 } },
    // Honda VTEC: rev past the crossover to hear the cam switch; failing = it never switches
    vtec:               { cyl: 4, turbo: "aucune", vtec: true, rpm: 3000, rev: true, longRev: true, fault: { noVtec: true } },
    // Pushrod V8 (GM LS3)
    "tiges-culbuteurs": { cyl: 8, turbo: "aucune", rpm: 1200, valves: true, fault: { tick: 4.5, knock: 0.12 } },
    compresseur:        { cyl: 8, turbo: "compresseur", rpm: 1500, rev: true, fault: { squeal: 0.9, noBoost: true } },
    intercooler:     { rpm: 2000, rev: true, fault: { hiss: 1.2, noBoost: true } },
    echappement:     { rpm: 1100, rev: true, fault: { exhaustLeak: 1 }, faultExhaust: "droit" },
    // Rotary (Mazda 13B): two rotors, no valves. Rotor 1 fires at k = 0 and 2, rotor 2 at k = 1 and 3.
    rotor:               { cyl: "r2", rpm: 1500, rev: true, fault: { weak: { k: 2, f: 0.4 } } },
    "carter-rotor":      { cyl: "r2", rpm: 1300, fault: { weak: { k: 1, f: 0.45 }, hiss: 0.2 } },
    "joints-apex":       { cyl: "r2", rpm: 1100, fault: { miss: { k: 0, p: 0.55 }, weak: { k: 2, f: 0.5 } } },
    "arbre-excentrique": { cyl: "r2", rpm: 1800, rev: true, fault: { knock: 0.55 } },
    "carters-lateraux":  { cyl: "r2", rpm: 1000, fault: { weak: { k: 3, f: 0.5 }, miss: { k: 3, p: 0.25 } } },
  };
  // English page ids → the same sounds
  const EN = { rings: "segments", "connecting-rod": "bielle", crankshaft: "vilebrequin", flywheel: "volant", "oil-pan": "carter",
    "cylinder-head": "culasse", "head-gasket": "joint-culasse", valves: "soupapes", camshaft: "arbre-a-cames", timing: "distribution",
    "spark-plug": "bougie", coil: "bobine", injector: "injecteur", intake: "admission", manifold: "collecteur", exhaust: "echappement",
    pushrods: "tiges-culbuteurs", "unequal-headers": "collecteur-inegal", "individual-throttles": "papillons-individuels", supercharger: "compresseur",
    "rotor-housing": "carter-rotor", "apex-seals": "joints-apex", "eccentric-shaft": "arbre-excentrique", "side-housings": "carters-lateraux" };

  const engine = new FiringOrderAudio.EngineAudio();
  let current = null, timers = [];
  const clear = () => { timers.forEach(clearTimeout); timers = []; };
  const reset = () => document.querySelectorAll(".play").forEach(b => { b.setAttribute("aria-pressed", "false"); b.textContent = b.textContent.replace("■", "▶"); });
  const stop = () => { clear(); engine.gas = false; engine.stop(); current = null; reset(); };

  document.querySelectorAll(".listen .play").forEach(btn => btn.onclick = async () => {
    const id = btn.closest(".listen").dataset.part, mode = btn.dataset.mode, key = id + mode;
    if (current === key) { stop(); return; }
    clear(); reset(); current = key;
    btn.setAttribute("aria-pressed", "true"); btn.textContent = btn.textContent.replace("▶", "■");
    const S = SOUNDS[EN[id] || id], broken = mode === "panne";
    engine.setCylinders(S.cyl || 6); engine.setTurbo(S.turbo || "biseq"); engine.setItb(!!S.itb);
    engine.setVtec(S.vtec ? { at: 5800 } : null);
    engine.limiter = S.vtec ? 8400 : S.cyl && String(S.cyl)[0] === "r" ? 8200 : S.cyl === "b4" ? 8000 : S.cyl === 8 ? 6600 : 7000;
    engine.setExhaust(broken && S.faultExhaust ? S.faultExhaust : "origine");
    engine.setEnabled("distribution", !!S.valves);
    engine.setFaults(broken ? S.fault : {});
    engine.target = S.rpm;
    if (!engine.running) { engine.rpm = S.rpm * 0.6; await engine.start(); }
    if (S.rev) {
      timers.push(setTimeout(() => { engine.gas = true; }, 1500));
      timers.push(setTimeout(() => { engine.gas = false; }, S.longRev ? 4200 : 2700));
    }
    timers.push(setTimeout(stop, 6500));
  });
})();
