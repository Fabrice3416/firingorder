// Firing Order — engine page: 3D view, tachometer, live sound, lab.
// The engine comes from <body data-engine="…">, the language from <html lang>.
(function () {
  const LANG = document.documentElement.lang === "en" ? "en" : "fr";
  const T = {
    fr: {
      partsPage: "pieces.html", label: "Moteur en vue éclatée, pièces numérotées",
      hint3d: "Faites glisser (ou flèches du clavier) pour tourner · cliquez une pièce pour l'isoler",
      hint2d: "Vue isométrique", no3d: "Votre navigateur ne peut pas afficher la vue 3D de ce moteur.",
      locale: "fr-FR", rpm: " tr/min", start: "Démarrer", stop: "Couper", gas: "Accélérateur", gasShort: "Gaz", neutral: "Point mort", driving: "En roulant", drift: "Drift", driftHint: "En drift, la voiture reste en 2e et les roues arrière patinent : gardez le pied enfoncé, écoutez les pneus et les coups d'embrayage qui relancent le moteur.", modeLabel: "Moteur", gearN: "N", gearX: g => `${g}e`, kmh: " km/h", driveHint: turbo => `En roulant, la boîte automatique change de rapport : pied au plancher, écoutez ${turbo ? "la décharge du turbo puis son sifflement qui repart" : "le régime chuter puis remonter"} à chaque passage.`, driveShort: "Rouler", seePart: "Voir la pièce →", close: "Fermer", dock: "Commandes du moteur",
      slow: x => `Mouvement ralenti ×${x} pour rester lisible`,
      warmOff: "Témoins orange : ils guident la chauffe du moteur, comme dans la M3.",
      warmCold: r => `Huile froide : restez sous ${r} tr/min. Chauffe accélérée pour la démonstration.`,
      warmHot: "Huile chaude : vous pouvez monter dans les tours.",
      names: { aucune: "atmosphérique", vnt: "turbo", petit: "petit turbo", moyen: "turbo", simple: "turbo simple", biseq: "biturbo séquentiel", quad: "quatre turbos ensemble", quadseq: "deux turbos, puis quatre", bi: "biturbo parallèle", compresseur: "compresseur volumétrique", origine: "échappement d'origine", sport: "échappement sport", droit: "échappement droit" },
      setup: (L, t, e, rotary, plain) => `Configuration : ${L.label} · ${plain ? "" : rotary ? "ordre des rotors " : "ordre d'allumage "}${L.order} · ${t} · ${e}`,
    },
    en: {
      partsPage: "parts.html", label: "Engine in exploded view, numbered parts",
      hint3d: "Drag (or use the arrow keys) to rotate · click a part to isolate it",
      hint2d: "Isometric view", no3d: "Your browser can't display the 3D view of this engine.",
      locale: "en-US", rpm: " rpm", start: "Start", stop: "Stop", gas: "Throttle", gasShort: "Gas", neutral: "Neutral", driving: "Driving", drift: "Drift", driftHint: "Drifting, the car stays in second gear with its rear wheels spinning: keep your foot down and listen to the tires, and to the clutch kicks that throw the revs back up.", modeLabel: "Engine", gearN: "N", gearX: g => `Gear ${g}`, kmh: " km/h", driveHint: turbo => `Driving, the automatic gearbox changes gear: floor it and listen to ${turbo ? "the dump valve, then the turbo spooling up again" : "the revs drop and climb again"} at every shift.`, driveShort: "Drive", seePart: "See the part →", close: "Close", dock: "Engine controls",
      slow: x => `Motion slowed down ×${x} so you can follow it`,
      warmOff: "Orange lights: they guide the engine's warm-up, as in the M3.",
      warmCold: r => `Cold oil: stay below ${r} rpm. Warm-up is sped up for this demo.`,
      warmHot: "Warm oil: you can use all the revs.",
      names: { aucune: "naturally aspirated", vnt: "turbo", petit: "small turbo", moyen: "turbo", simple: "single turbo", biseq: "sequential twin-turbo", quad: "four turbos together", quadseq: "two turbos, then four", bi: "parallel twin-turbo", compresseur: "supercharged", origine: "stock exhaust", sport: "sport exhaust", droit: "straight-pipe exhaust" },
      setup: (L, t, e, rotary, plain) => `Setup: ${L.label} · ${plain ? "" : rotary ? "rotor order " : "firing order "}${L.order} · ${t} · ${e}`,
    },
  }[LANG];

  // One profile per engine: model, stock setup, part names and links, tachometer and rev limiter.
  const PROFILES = {
    "2jz": {
      stock: { cyl: 6, turbo: "biseq", exhaust: "origine" },
      model: null, names: (c, l) => FiringOrderIso.partNames(c, l),
      stockName: { fr: "Toyota 2JZ-GTE d'origine", en: "Stock Toyota 2JZ-GTE" },
      modName: { fr: "Moteur modifié — ce n'est plus un 2JZ-GTE d'origine", en: "Modified engine — no longer a stock 2JZ-GTE" },
      mats: { fr: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Fonte", 6: "Acier forgé", 7: "Alu · acier", 8: "Fonte", 9: "—", 10: "Acier" },
              en: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Cast iron", 6: "Forged steel", 7: "Alu · steel", 8: "Cast iron", 9: "—", 10: "Steel" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" } },
      tach: { max: 8000, red: 6800 }, limiter: 7000, iso: true,
    },
    "rb26": {
      stock: { cyl: 6, turbo: "bi", exhaust: "origine", itb: true },
      model: null, names: (c, l) => FiringOrderIso.partNames(Object.assign({ itb: true }, c), l),
      stockName: { fr: "Nissan RB26DETT d'origine", en: "Stock Nissan RB26DETT" },
      modName: { fr: "Moteur modifié — ce n'est plus un RB26DETT d'origine", en: "Modified engine — no longer a stock RB26DETT" },
      mats: { fr: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Fonte", 6: "Acier forgé", 7: "Acier", 8: "Fonte", 9: "—", 10: "Acier", 11: "Alu", 12: "Alu" },
              en: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Cast iron", 6: "Forged steel", 7: "Steel", 8: "Cast iron", 9: "—", 10: "Steel", 11: "Alu", 12: "Alu" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement", 11: "compresseur", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust", 11: "supercharger", 12: "individual-throttles" } },
      tach: { max: 9000, red: 8000 }, limiter: 8000, iso: true,
    },
    "s54": {
      stock: { cyl: 6, turbo: "aucune", exhaust: "origine", itb: true },
      // Orange lights on the rev counter while the oil is cold (BMW press kit, 2000). Real warm-up takes minutes; here, seconds.
      warmup: { from: 4000, to: 7500, red: [8000, 8500], seconds: 28 },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 7: "Oil pan with two pickups", 9: "Double timing chain, VANOS" } : { 7: "Carter d'huile à deux aspirations", 9: "Distribution par chaîne double, VANOS" },
        c.turbo === "aucune" ? { 8: l === "en" ? "Two 3-into-1 exhaust manifolds" : "Deux collecteurs d'échappement 3 en 1" } : {}),
      stockName: { fr: "BMW S54 d'origine (M3 E46)", en: "Stock BMW S54 (E46 M3)" },
      modName: { fr: "Moteur modifié — ce n'est plus un S54 d'origine", en: "Modified engine — no longer a stock S54" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "Alu coulé · acier forgé", 5: "Fonte", 6: "Acier forgé", 7: "—", 8: "Inox", 9: "—", 10: "—", 12: "—" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "Cast alu · forged steel", 5: "Cast iron", 6: "Forged steel", 7: "—", 8: "Stainless", 9: "—", 10: "—", 12: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 12: "individual-throttles" } },
      tach: { max: 9000, red: 8000 }, limiter: 8000, iso: true,
    },
    "b18c": {
      stock: { cyl: 4, turbo: "aucune", exhaust: "origine", vtec: true }, vtecAt: 5700,
      model: null, names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l),   // one coil inside a distributor
        c.cyl === 4 ? { 2: l === "en" ? "Distributor and ignition coil" : "Allumeur et bobine" } : {}),
      stockName: { fr: "Honda B18C Type R d'origine", en: "Stock Honda B18C Type R" },
      modName: { fr: "Moteur modifié — ce n'est plus un B18C d'origine", en: "Modified engine — no longer a stock B18C" },
      mats: { fr: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Alu, chemises fonte", 6: "Acier forgé", 7: "Acier", 8: "Acier", 9: "—", 10: "Acier", 11: "Alu", 12: "Alu" },
              en: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Alu, iron liners", 6: "Forged steel", 7: "Steel", 8: "Steel", 9: "—", 10: "Steel", 11: "Alu", 12: "Alu" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "vtec", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 11: "compresseur", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "vtec", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 11: "supercharger", 12: "individual-throttles" } },
      tach: { max: 10000, red: 8400 }, limiter: 8600, iso: true,
    },
    "ej20": {
      stock: { cyl: "b4", turbo: "simple", exhaust: "origine" },
      model: window.FiringOrderBoxer && FiringOrderBoxer.buildBoxer, names: (c, l) => FiringOrderBoxer.boxerNames(c, l),
      stockName: { fr: "Subaru EJ20 turbo d'origine", en: "Stock Subaru EJ20 turbo" },
      modName: { fr: "Moteur modifié — ce n'est plus un EJ20 d'origine", en: "Modified engine — no longer a stock EJ20" },
      mats: { fr: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Alu", 6: "Acier", 7: "Acier", 8: "Acier", 9: "—", 10: "Acier", 11: "Alu", 13: "Alu" },
              en: { 1: "Alu", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Alu", 6: "Steel", 7: "Steel", 8: "Steel", 9: "—", 10: "Steel", 11: "Alu", 13: "Alu" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur-inegal", 9: "distribution", 10: "echappement", 11: "admission", 13: "intercooler" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "unequal-headers", 9: "timing", 10: "exhaust", 11: "intake", 13: "intercooler" } },
      tach: { max: 9000, red: 8000 }, limiter: 8000, iso: false,
    },
    "beetle": {
      stock: { cyl: "b4a", turbo: "aucune", exhaust: "origine" },
      model: window.FiringOrderBoxer && FiringOrderBoxer.buildBoxer, names: (c, l) => FiringOrderBoxer.boxerNames(c, l),
      stockName: { fr: "Moteur de Coccinelle 1200 d'origine", en: "Stock Beetle 1200 engine" },
      modName: { fr: "Moteur modifié — ce n'est plus un moteur de Coccinelle d'origine", en: "Modified engine — no longer a stock Beetle engine" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Magnésium", 6: "Acier forgé", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 12: "Tôle d'acier", 13: "—", 14: "Fonte" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Magnesium", 6: "Forged steel", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 12: "Sheet steel", 13: "—", 14: "Cast iron" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bougie", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "tiges-culbuteurs", 10: "echappement", 11: "admission", 12: "refroidissement-air", 13: "intercooler", 14: "refroidissement-air" },
               en: { 1: "valve-cover", 2: "spark-plug", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "pushrods", 10: "exhaust", 11: "intake", 12: "air-cooling", 13: "intercooler", 14: "air-cooling" } },
      // Approximate dial: VW gives peak power at 3,600 rpm (1200) and no red line.
      tach: { max: 6000, red: 4500 }, limiter: 4600, iso: false,
    },
    "mezger": {
      stock: { cyl: "b6", turbo: "aucune", exhaust: "origine" },
      model: window.FiringOrderBoxer && FiringOrderBoxer.buildBoxer,
      names: (c, l) => Object.assign(FiringOrderBoxer.boxerNames(c, l), l === "en"
        ? { 2: `Ignition ×${c.cyl === "b6" ? 6 : 4}`, 4: `Pistons and titanium rods ×${c.cyl === "b6" ? 6 : 4}`, 6: "Crankshaft", 7: "Dry-sump oil system", 9: "Timing chains (4 camshafts)", 11: "Resonance intake" }
        : { 2: `Allumage ×${c.cyl === "b6" ? 6 : 4}`, 4: `Pistons et bielles en titane ×${c.cyl === "b6" ? 6 : 4}`, 6: "Vilebrequin", 7: "Carter sec", 9: "Distribution par chaînes (4 arbres à cames)", 11: "Admission à résonance" }),
      stockName: { fr: "Porsche Mezger 3.8 d'origine (911 GT3)", en: "Stock Porsche Mezger 3.8 (911 GT3)" },
      modName: { fr: "Moteur modifié — ce n'est plus un Mezger d'origine", en: "Modified engine — no longer a stock Mezger" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "Alu forgé · titane", 5: "Alu, Nikasil", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 13: "—" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "Forged alu · titanium", 5: "Alu, Nikasil", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 13: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bougie", 3: "culasse", 4: "bielle", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 11: "admission", 13: "intercooler" },
               en: { 1: "valve-cover", 2: "spark-plug", 3: "cylinder-head", 4: "connecting-rod", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 11: "intake", 13: "intercooler" } },
      tach: { max: 10000, red: 8500 }, limiter: 8500, iso: false,
    },
    "coyote": {
      stock: { cyl: 8, turbo: "aucune", exhaust: "origine" },
      // Ford's firing order, and the same order in the 3D model's numbering: Ford puts 1-4 on one bank and 5-8 on the other
      // (specialist sources), the model numbers odd on one bank and even on the other.
      orderLabel: { fr: "1-5-4-8-6-3-7-2", en: "1-5-4-8-6-3-7-2" }, phaseOrder: "1-2-7-8-4-5-6-3",
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 3: "Cylinder heads ×2 (32 valves) and intake", 9: "Timing chains, 4 camshafts" } : { 3: "Culasses ×2 (32 soupapes) et admission", 9: "Distribution par chaînes, 4 arbres à cames" }),
      stockName: { fr: "Ford Coyote 5.0 d'origine (Mustang GT)", en: "Stock Ford Coyote 5.0 (Mustang GT)" },
      modName: { fr: "Moteur modifié — ce n'est plus un Coyote d'origine", en: "Modified engine — no longer a stock Coyote" },
      mats: { fr: { 1: "Composite", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "Acier forgé", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—" },
              en: { 1: "Composite", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "Forged steel", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 11: "compresseur" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 11: "supercharger" } },
      tach: { max: 9000, red: 7500 }, limiter: 7500, iso: true,
    },
    "ls3": {
      stock: { cyl: 8, turbo: "aucune", exhaust: "origine", ohv: true },
      model: null, names: (c, l) => FiringOrderIso.partNames(Object.assign({ ohv: true }, c), l),
      stockName: { fr: "GM LS3 d'origine", en: "Stock GM LS3" },
      modName: { fr: "Moteur modifié — ce n'est plus un LS3 d'origine", en: "Modified engine — no longer a stock LS3" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "Alu · acier", 5: "Alu, chemises fonte", 6: "Fonte nodulaire", 7: "Alu", 8: "Fonte", 9: "Acier", 10: "Acier", 11: "Alu" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "Alu · steel", 5: "Alu, iron liners", 6: "Nodular iron", 7: "Alu", 8: "Cast iron", 9: "Steel", 10: "Steel", 11: "Alu" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "tiges-culbuteurs", 10: "echappement", 11: "compresseur" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "pushrods", 10: "exhaust", 11: "supercharger" } },
      tach: { max: 8000, red: 6600 }, limiter: 6600, iso: true,
    },
    "ecoboost": {
      stock: { cyl: 3, turbo: "petit", exhaust: "origine" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), c.cyl === 3 ? (l === "en"
        ? { 3: "Cylinder head, 12 valves, built-in manifold", 8: c.turbo === "petit" ? "Exhaust outlet and small turbo" : "Exhaust outlet", 9: "Timing belt in oil" }
        : { 3: "Culasse 12 soupapes, collecteur intégré", 8: c.turbo === "petit" ? "Sortie d'échappement et petit turbo" : "Sortie d'échappement", 9: "Courroie de distribution dans l'huile" }) : {}),
      stockName: { fr: "Ford 1.0 EcoBoost 125 ch d'origine", en: "Stock Ford 1.0 EcoBoost 125 PS" },
      modName: { fr: "Moteur modifié — ce n'est plus un 1.0 EcoBoost d'origine", en: "Modified engine — no longer a stock 1.0 EcoBoost" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Fonte", 6: "Fonte", 7: "—", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Cast iron", 6: "Cast iron", 7: "—", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" } },
      // Approximate dial: peak power comes at 6,000 rpm; no official red line was found.
      tach: { max: 8000, red: 6500 }, limiter: 6500, iso: true,
    },
    "tdi": {
      stock: { cyl: "d4", turbo: "vnt", exhaust: "origine" },
      // No official firing order or rev limit was found: the page states only what is sure.
      orderLabel: { fr: "une explosion tous les demi-tours", en: "one combustion every half turn" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), c.cyl === "d4"
        ? (l === "en" ? { 2: "Glow plugs ×4 (no spark plugs)", 3: "Cylinder head", 6: "Crankshaft", 9: "Timing belt" }
                      : { 2: "Bougies de préchauffage ×4 (pas de bougies d'allumage)", 3: "Culasse", 6: "Vilebrequin", 9: "Distribution par courroie" })
        : {}),
      stockName: { fr: "Volkswagen 1.9 TDI 90 ch d'origine", en: "Stock Volkswagen 1.9 TDI 90 PS" },
      modName: { fr: "Moteur modifié — ce n'est plus un 1.9 TDI d'origine", en: "Modified engine — no longer a stock 1.9 TDI" },
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "—", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "—", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bougie", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "spark-plug", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" } },
      // Approximate dial: peak power comes at 3,750-4,000 rpm; no official red line was found.
      tach: { max: 6000, red: 4500 }, limiter: 4700, iso: true,
    },
    "f20c": {
      stock: { cyl: 4, turbo: "aucune", exhaust: "origine", vtec: true }, vtecAt: 5850,
      // Honda publishes no firing order for the F20C: the page says what is true of any four-stroke inline-4.
      orderLabel: { fr: "une explosion tous les demi-tours", en: "one combustion every half turn" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 2: `Plug-top ignition coils ×${c.cyl || 4}`, 5: "Aluminium block, FRM cylinder sleeves", 6: "Forged crankshaft", 9: "Silent chain and gears to the cams" }
        : { 2: `Bobines sur bougies ×${c.cyl || 4}`, 5: "Bloc alu, chemises FRM", 6: "Vilebrequin forgé", 9: "Chaîne silencieuse et pignons vers les cames" }),
      stockName: { fr: "Honda F20C d'origine (S2000)", en: "Stock Honda F20C (S2000)" },
      modName: { fr: "Moteur modifié — ce n'est plus un F20C d'origine", en: "Modified engine — no longer a stock F20C" },
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "Alu forgé · acier forgé", 5: "Alu, chemises FRM", 6: "Acier forgé", 7: "—", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "—", 4: "Forged alu · forged steel", 5: "Alu, FRM sleeves", 6: "Forged steel", 7: "—", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "vtec", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 11: "compresseur", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "vtec", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 11: "supercharger", 12: "individual-throttles" } },
      tach: { max: 10000, red: 9000 }, limiter: 9000, iso: true,
    },
    "4g63": {
      stock: { cyl: 4, turbo: "moyen", exhaust: "origine", balance: true },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en" ? { 9: "Timing belt and balance shaft belt" } : { 9: "Courroies de distribution et d'équilibrage" }),
      stockName: { fr: "Mitsubishi 4G63 d'origine (Evo IX)", en: "Stock Mitsubishi 4G63 (Evo IX)" },
      modName: { fr: "Moteur modifié — ce n'est plus un 4G63 d'origine", en: "Modified engine — no longer a stock 4G63" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "Alu · acier forgé", 5: "Fonte", 6: "Acier forgé", 7: "—", 8: "—", 9: "—", 10: "—", 13: "—" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "Alu · forged steel", 5: "Cast iron", 6: "Forged steel", 7: "—", 8: "—", 9: "—", 10: "—", 13: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement", 13: "arbre-equilibrage" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust", 13: "balance-shaft" } },
      tach: { max: 9000, red: 7000 }, limiter: 7600, iso: true,
    },
    "sr20det": {
      stock: { cyl: 4, turbo: "moyen", exhaust: "origine" },
      variant: { cyl: 4, turbo: "moyen", exhaust: "origine", itb: true },
      variantName: { fr: "SR20DET à quatre papillons, comme sur la Pulsar GTI-R", en: "SR20DET with four throttles, as on the Pulsar GTI-R" },
      drift: true,
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en" ? { 9: "Timing chain" } : { 9: "Distribution par chaîne" }),
      stockName: { fr: "Nissan SR20DET d'origine (Silvia S15)", en: "Stock Nissan SR20DET (Silvia S15)" },
      modName: { fr: "Moteur modifié — ce n'est plus un SR20DET d'origine", en: "Modified engine — no longer a stock SR20DET" },
      mats: { fr: { 1: "Alu", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "—", 7: "Alu · acier", 8: "—", 9: "—", 10: "—", 12: "—" },
              en: { 1: "Alu", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "—", 7: "Alu · steel", 8: "—", 9: "—", 10: "—", 12: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust", 12: "individual-throttles" } },
      // Approximate dial: peak power comes at 6,400 rpm; no official red line was found.
      tach: { max: 9000, red: 7000 }, limiter: 7200, iso: true,
    },
    "audi5": {
      stock: { cyl: 5, turbo: "moyen", exhaust: "origine" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en" ? { 9: "Timing chains, gearbox side" } : { 9: "Distribution par chaînes, côté boîte" },
        c.cyl === 5 ? (l === "en" ? { 6: "Hollow-bored crankshaft, 6 main bearings" } : { 6: "Vilebrequin percé, 6 paliers" }) : {}),
      stockName: { fr: "Audi 2.5 TFSI d'origine (400 ch)", en: "Stock Audi 2.5 TFSI (400 PS)" },
      modName: { fr: "Moteur modifié — ce n'est plus un 2.5 TFSI d'origine", en: "Modified engine — no longer a stock 2.5 TFSI" },
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "Alu · acier forgé", 5: "Alu", 6: "Acier forgé", 7: "Magnésium · alu", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "—", 4: "Alu · forged steel", 5: "Alu", 6: "Forged steel", 7: "Magnesium · alu", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" } },
      tach: { max: 8000, red: 7000 }, limiter: 7000, iso: true,   // 7,000 rpm redline: Car and Driver, 2022 RS 3
    },
    "vr38": {
      stock: { cyl: "v6", turbo: "bi", exhaust: "origine" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en" ? { 9: "Timing chains" } : { 9: "Distribution par chaîne" },
        c.cyl === "v6" ? { 5: l === "en" ? "V6 block, cylinders without liners" : "Bloc V6, cylindres sans chemises" } : {},
        c.cyl === "v6" && c.turbo === "bi" ? { 8: l === "en" ? "Two manifolds with built-in turbos" : "Deux collecteurs à turbo intégré" } : {}),
      stockName: { fr: "Nissan VR38DETT d'origine (GT-R R35)", en: "Stock Nissan VR38DETT (R35 GT-R)" },
      modName: { fr: "Moteur modifié — ce n'est plus un VR38DETT d'origine", en: "Modified engine — no longer a stock VR38DETT" },
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust" } },
      tach: { max: 8000, red: 7000 }, limiter: 7000, iso: true,
    },
    "w16": {
      stock: { cyl: "w16", turbo: "quadseq", exhaust: "origine" },
      variant: { cyl: "w16", turbo: "quad", exhaust: "origine" },      // also a factory setup: the Veyron
      variantName: { fr: "Bugatti W16, turbos montés comme sur la Veyron", en: "Bugatti W16, turbos set up as on the Veyron" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 2: "Ignition ×" + (c.cyl === "w16" ? 16 : c.cyl), 7: "Dry-sump oil system", 9: "Timing chains" } : { 2: "Allumage ×" + (c.cyl === "w16" ? 16 : c.cyl), 7: "Carter sec", 9: "Distribution par chaîne" },
        c.cyl === "w16" ? { 3: l === "en" ? "Cylinder heads ×2, 64 valves" : "Culasses ×2, 64 soupapes" } : {}),
      stockName: { fr: "Bugatti W16 d'origine (Chiron)", en: "Stock Bugatti W16 (Chiron)" },
      modName: { fr: "Moteur modifié — ce n'est plus un W16 d'origine", en: "Modified engine — no longer a stock W16" },
      // Veyron materials (Bugatti press kit, 2015); the carbon intake and titanium exhaust are the Chiron's.
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "Titane (bielles)", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "Titane", 11: "Carbone" },
              en: { 1: "—", 2: "—", 3: "—", 4: "Titanium (rods)", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "Titanium", 11: "Carbon" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bougie", 3: "culasse", 4: "bielle", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "turbo", 9: "distribution", 10: "echappement", 11: "intercooler" },
               en: { 1: "valve-cover", 2: "spark-plug", 3: "cylinder-head", 4: "connecting-rod", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "turbo", 9: "timing", 10: "exhaust", 11: "intercooler" } },
      tach: { max: 8000, red: 6800 }, limiter: 6800, iso: true,   // Bugatti: the Super Sport gained 300 rpm, to 7,100
    },
    "lfa": {
      stock: { cyl: 10, turbo: "aucune", exhaust: "origine", itb: true },
      quick: 2.4,                                        // Lexus quotes 0.6 s from idle to 9,000 rpm
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 3: `Cylinder heads ×2 (${c.cyl * 4} valves) and intake`, 7: "Dry-sump oil system", 9: "Gears and timing chains" }
        : { 3: `Culasses ×2 (${c.cyl * 4} soupapes) et admission`, 7: "Carter sec", 9: "Distribution par pignons et chaînes" }),
      stockName: { fr: "Lexus 1LR-GUE d'origine (LFA)", en: "Stock Lexus 1LR-GUE (LFA)" },
      modName: { fr: "Moteur modifié — ce n'est plus un 1LR-GUE d'origine", en: "Modified engine — no longer a stock 1LR-GUE" },
      mats: { fr: { 1: "Magnésium", 2: "—", 3: "Alu", 4: "Alu forgé · titane", 5: "Alu", 6: "—", 7: "—", 8: "Inox", 9: "—", 10: "Titane", 12: "—" },
              en: { 1: "Magnesium", 2: "—", 3: "Alu", 4: "Forged alu · titanium", 5: "Alu", 6: "—", 7: "—", 8: "Stainless", 9: "—", 10: "Titanium", 12: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement", 12: "papillons-individuels" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust", 12: "individual-throttles" } },
      tach: { max: 10000, red: 9000 }, limiter: 9000, iso: true,
    },
    "f136": {
      stock: { cyl: "v8f", turbo: "aucune", exhaust: "origine" },
      model: null,
      names: (c, l) => Object.assign(FiringOrderIso.partNames(c, l), l === "en"
        ? { 3: "Cylinder heads ×2 (32 valves) and variable intake", 7: "Dry-sump oil system", 9: "Timing chains" }
        : { 3: "Culasses ×2 (32 soupapes) et admission variable", 7: "Carter sec", 9: "Distribution par chaînes" },
        c.cyl === "v8f" ? (l === "en" ? { 6: "Flat-plane crankshaft (180°)" } : { 6: "Vilebrequin plat (manetons à 180°)" }) : {}),
      stockName: { fr: "Ferrari F136 d'origine (458 Italia)", en: "Stock Ferrari F136 (458 Italia)" },
      modName: { fr: "Moteur modifié — ce n'est plus un F136 d'origine", en: "Modified engine — no longer a stock F136" },
      mats: { fr: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" },
              en: { 1: "—", 2: "—", 3: "Alu", 4: "—", 5: "Alu", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—" } },
      gloss: { fr: { 1: "couvre-culasse", 2: "bobine", 3: "culasse", 4: "piston", 5: "bloc", 6: "vilebrequin", 7: "carter", 8: "collecteur", 9: "distribution", 10: "echappement" },
               en: { 1: "valve-cover", 2: "coil", 3: "cylinder-head", 4: "piston", 5: "block", 6: "crankshaft", 7: "oil-pan", 8: "manifold", 9: "timing", 10: "exhaust" } },
      tach: { max: 10000, red: 9000 }, limiter: 9000, iso: true,
    },
    "13b": {
      stock: { cyl: "r2", turbo: "biseq", exhaust: "origine" },
      model: window.FiringOrderRotary && FiringOrderRotary.buildRotary, names: (c, l) => FiringOrderRotary.rotaryNames(c, l),
      stockName: { fr: "Mazda 13B-REW d'origine", en: "Stock Mazda 13B-REW" },
      modName: { fr: "Moteur modifié — ce n'est plus un 13B-REW d'origine", en: "Modified engine — no longer a stock 13B-REW" },
      mats: { fr: { 1: "Acier", 2: "Fonte", 3: "Alu chromé", 4: "Fonte", 5: "Fonte", 6: "Fonte", 7: "Acier forgé", 8: "Acier", 9: "Alu", 10: "Fonte", 11: "—", 12: "Acier" },
              en: { 1: "Steel", 2: "Cast iron", 3: "Chromed alu", 4: "Cast iron", 5: "Cast iron", 6: "Cast iron", 7: "Forged steel", 8: "Steel", 9: "Alu", 10: "Cast iron", 11: "—", 12: "Steel" } },
      gloss: { fr: { 1: "arbre-excentrique", 2: "carters-lateraux", 3: "carter-rotor", 4: "rotor", 5: "carters-lateraux", 6: "carters-lateraux", 7: "arbre-excentrique", 8: "carter", 9: "admission", 10: "turbo", 11: "bougie", 12: "echappement" },
               en: { 1: "eccentric-shaft", 2: "side-housings", 3: "rotor-housing", 4: "rotor", 5: "side-housings", 6: "side-housings", 7: "eccentric-shaft", 8: "oil-pan", 9: "intake", 10: "turbo", 11: "spark-plug", 12: "exhaust" } },
      tach: { max: 10000, red: 8000 }, limiter: 8200, iso: false, rotary: true,
    },
    "20b": {
      stock: { cyl: "r3", turbo: "biseq", exhaust: "origine" },
      // The rotor order is not published, only the 120-degree spacing.
      orderLabel: { fr: "une explosion tous les tiers de tour", en: "one combustion every third of a turn" },
      model: window.FiringOrderRotary && FiringOrderRotary.buildRotary, names: (c, l) => FiringOrderRotary.rotaryNames(c, l),
      stockName: { fr: "Mazda 20B-REW d'origine (Eunos Cosmo)", en: "Stock Mazda 20B-REW (Eunos Cosmo)" },
      modName: { fr: "Moteur modifié — ce n'est plus un 20B-REW d'origine", en: "Modified engine — no longer a stock 20B-REW" },
      mats: { fr: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "—", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 12: "—" },
              en: { 1: "—", 2: "—", 3: "—", 4: "—", 5: "—", 6: "—", 7: "—", 8: "—", 9: "—", 10: "—", 11: "—", 12: "—" } },
      gloss: { fr: { 1: "arbre-excentrique", 2: "carters-lateraux", 3: "carter-rotor", 4: "rotor", 5: "carters-lateraux", 6: "carters-lateraux", 7: "arbre-excentrique", 8: "carter", 9: "admission", 10: "turbo", 11: "bougie", 12: "echappement" },
               en: { 1: "eccentric-shaft", 2: "side-housings", 3: "rotor-housing", 4: "rotor", 5: "side-housings", 6: "side-housings", 7: "eccentric-shaft", 8: "oil-pan", 9: "intake", 10: "turbo", 11: "spark-plug", 12: "exhaust" } },
      // 7,000 rpm red line: AutoSpeed's 2002 road test, the only serious source (Mazda's figure was not found).
      tach: { max: 9000, red: 7000 }, limiter: 7200, iso: false, rotary: true,
    },
  };
  const P = PROFILES[document.body.dataset.engine] || PROFILES["2jz"];
  const $ = id => document.getElementById(id);
  const same = (a, b) => a.cyl === b.cyl && a.turbo === b.turbo && a.exhaust === b.exhaust && !!a.vtec === !!b.vtec && !!a.als === !!b.als && !!a.itb === !!b.itb;

  // ---- Drawing: a real 3D view, or the flat drawing if the browser can't do it ----
  const host = $("engine");
  const cfg = Object.assign({}, P.stock);
  const use3d = window.FiringOrder3D && FiringOrder3D.supported;
  let exploded = true, view = { highlight() {}, setMode() {}, setExploded() {} };
  const markLegend = id => document.querySelectorAll("#parts li").forEach(li => li.classList.toggle("active", li.dataset.id == id));
  // Card shown on the 3D view when a part is tapped (phones and tablets, where the parts list is out of sight)
  const card = document.createElement("div");
  card.className = "part-card"; card.hidden = true; card.setAttribute("role", "status");
  const showCard = id => {
    if (id == null || !use3d) { card.hidden = true; return; }
    const names = P.names(cfg, LANG);
    if (!names[id]) { card.hidden = true; return; }
    card.innerHTML = `<span class="num">${id}</span><div class="pc-text"><b>${names[id]}</b><small>${P.mats[LANG][id] || ""}</small></div>` +
      `<a href="${T.partsPage}#${P.gloss[LANG][id]}">${T.seePart}</a><button type="button" class="pc-close" aria-label="${T.close}">×</button>`;
    card.hidden = false;
    card.querySelector(".pc-close").onclick = () => { view.highlight(null); markLegend(null); card.hidden = true; };
  };

  if (use3d) {
    host.innerHTML = `<canvas class="engine3d" tabindex="0" role="img" aria-label="${T.label}"></canvas>`;
    view = FiringOrder3D.create(host.querySelector("canvas"), { cfg, exploded, model: P.model, onSelect: id => { markLegend(id); showCard(id); }, onHover: markLegend });
    host.after(card);                                    // right under the 3D view, so it never hides the part
    $("b-reset").hidden = false;
    $("b-reset").onclick = () => view.resetView();
  } else if (!P.iso) {
    host.innerHTML = `<p class="stage-fallback">${T.no3d}</p>`;
  }

  const drawEngine = () => {
    if (use3d) view.setConfig(cfg);
    else if (P.iso) {
      host.innerHTML = "";
      view = FiringOrderIso.renderEngine(host, { scale: 7, exploded: true, cfg, label: T.label });
      view.svg.style.height = "100%";
      view.setMode(exploded);
    }
    const names = P.names(cfg, LANG), list = $("parts");
    list.innerHTML = Object.keys(names).map(id =>
      `<li data-id="${id}"><span class="num">${id}</span><a href="${T.partsPage}#${P.gloss[LANG][id]}">${names[id]}</a><span class="mat">${P.mats[LANG][id]}</span></li>`).join("");
    list.querySelectorAll("li").forEach(li => {
      li.onmouseenter = () => view.highlight(li.dataset.id);
      li.onmouseleave = () => view.highlight(null);
    });
    $("parts-title").textContent = $("parts-title").textContent.replace(/\d+/, Object.keys(names).length);
    $("stage-note").textContent = (use3d ? T.hint3d : T.hint2d) + " · " + (same(cfg, P.stock) ? P.stockName[LANG] : P.variant && same(cfg, P.variant) ? P.variantName[LANG] : P.modName[LANG]);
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

  // ---- Tachometer: 0 to max over the half circle drawn in the page, red zone from the redline ----
  const MAX = P.tach.max, A0 = -90, A1 = 90, CX = 120, CY = 120;
  const ang = r => A0 + (A1 - A0) * r / MAX;
  const pt = (deg, rad) => [CX + rad * Math.sin(deg * Math.PI / 180), CY - rad * Math.cos(deg * Math.PI / 180)];
  const ticks = $("ticks"), labels = $("labels");
  for (let r = 0; r <= MAX; r += 500) {
    const major = r % 1000 === 0, [x1, y1] = pt(ang(r), 100), [x2, y2] = pt(ang(r), major ? 86 : 93);
    ticks.insertAdjacentHTML("beforeend", `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke-width="${major ? 2 : 1}"/>`);
    if (major) { const [lx, ly] = pt(ang(r), 74); labels.insertAdjacentHTML("beforeend", `<text x="${lx}" y="${ly + 4}">${r / 1000}</text>`); }
  }
  const [rx0, ry0] = pt(ang(P.tach.red), 95), [rx1, ry1] = pt(ang(MAX), 95);
  $("redzone").setAttribute("d", `M${rx0} ${ry0} A95 95 0 0 1 ${rx1} ${ry1}`);
  const needle = $("needle"), rpm = $("rpm"), read = $("rpm-read");
  const setNeedle = v => {
    const [x, y] = pt(ang(v), 86);
    needle.setAttribute("x2", x); needle.setAttribute("y2", y);
    read.textContent = (Math.round(v / 10) * 10).toLocaleString(T.locale) + T.rpm;
  };
  setNeedle(0);

  // ---- Running engine: parts move with the revs, slowed down so the eye can follow ----
  const motionNote = document.createElement("div");
  motionNote.className = "motion-note"; motionNote.hidden = true;
  host.parentElement.appendChild(motionNote);
  let angle = 0, lastT = 0, phases = {}, period = 720;
  const updatePhases = () => {
    const L = FiringOrderAudio.layout(cfg.cyl, LANG);
    phases = {};
    if (P.rotary) {           // each rotor fires once per shaft turn
      period = 360;
      L.order.split("-").forEach((r, k) => { phases[Number(r.slice(1))] = L.fires[k] % 360; });
    } else {                  // cylinder number -> crank angle of its combustion, in firing order
      period = 720;
      // A profile can give its own order in the 3D model's numbering (Ford numbers its cylinders differently from GM).
      const own = P.phaseOrder && cfg.cyl === P.stock.cyl ? P.phaseOrder : null;
      (own || L.phaseOrder || L.order).split("-").forEach((c, k) => { phases[Number(c)] = L.fires[k]; });
    }
  };
  updatePhases();
  const moveParts = rpmNow => {
    const now = performance.now(), dt = lastT ? Math.min(0.05, (now - lastT) / 1000) : 0; lastT = now;
    const visualTurns = 0.35 + rpmNow / 2600;                 // turns per second on screen
    angle = (angle + visualTurns * 360 * dt) % 720;
    view.setMotion && view.setMotion({ angle, phases, period, vtec: !!engine.vtecOn });
    if (lamp) lamp.classList.toggle("on", !!engine.vtecOn);
    const factor = Math.max(1, Math.round((rpmNow / 60) / visualTurns));
    motionNote.hidden = false; motionNote.textContent = T.slow(factor);
  };
  const restParts = () => { lastT = 0; view.setMotion && view.setMotion(null); motionNote.hidden = true; };

  // ---- Sound ----
  const engine = new FiringOrderAudio.EngineAudio();
  engine.limiter = P.limiter; engine.redline = P.tach.red; engine.quick = P.quick || 1;
  engine.setCylinders(cfg.cyl); engine.setTurbo(cfg.turbo); engine.setExhaust(cfg.exhaust); engine.setItb(cfg.itb);
  const vtecSetting = () => engine.setVtec(cfg.vtec && P.vtecAt ? { at: P.vtecAt } : null);
  vtecSetting();
  // Dashboard-style VTEC light on the tachometer panel
  let lamp = null;
  if (P.vtecAt) {
    lamp = document.createElement("span"); lamp.className = "vtec-lamp"; lamp.textContent = "VTEC";
    $("rpm-read").parentElement.appendChild(lamp);
  }
  // Warm-up lights around the dial: orange ones go out one by one as the oil warms, the last orange and the reds stay
  if (P.warmup) {
    const W = P.warmup, svg = needle.ownerSVGElement, dots = [], note = document.createElement("p");
    const dot = (r, cls) => {
      const c = document.createElementNS("http://www.w3.org/2000/svg", "circle"), [x, y] = pt(ang(r), 109);
      c.setAttribute("cx", x); c.setAttribute("cy", y); c.setAttribute("r", 4); c.setAttribute("class", "warm " + cls); svg.appendChild(c); return c;
    };
    for (let r = W.from; r <= W.to; r += 500) dots.push(dot(r, "amber"));
    const reds = W.red.map(r => dot(r, "red"));
    note.className = "warm-note"; $("rpm-read").parentElement.after(note);
    let t0 = 0, shown = "";
    const tick = () => {
      if (!engine.running) t0 = 0; else if (!t0) t0 = performance.now();
      const out = t0 ? Math.min(dots.length - 1, Math.floor((performance.now() - t0) / 1000 / W.seconds * dots.length)) : 0;
      dots.forEach((d, i) => d.classList.toggle("on", !!t0 && i >= out));
      reds.forEach(d => d.classList.toggle("on", !!t0));
      const text = !t0 ? T.warmOff : out < dots.length - 1 ? T.warmCold((W.from + out * 500).toLocaleString(T.locale)) : T.warmHot;
      if (text !== shown) note.textContent = shown = text;
    };
    tick(); setInterval(tick, 250);
  }
  const bStart = $("b-start"), bGas = $("b-gas"), targetRead = $("target-read");
  bStart.onclick = async () => {
    if (engine.running) {
      engine.stop(); setPedal(0); bStart.textContent = T.start; setPedalEnabled(false); rpm.disabled = true;
      let v = engine.rpm; const fall = () => {
        v = Math.max(0, v - 160); setNeedle(v);
        if (v > 0 && !engine.running) { moveParts(v * 0.5); requestAnimationFrame(fall); } else if (!engine.running) restParts();
      }; fall();
      return;
    }
    engine.rpm = 300; engine.idle = engine.target = Number(rpm.value); // cranking, then settles at this engine's idle
    await engine.start();
    bStart.textContent = T.stop; setPedalEnabled(true); rpm.disabled = engine.drive;
  };
  // ---- Throttle pedal: press the bar, further right = more throttle; it springs back when released ----
  const pedals = new Set();
  let pedalValue = 0;
  function setPedal(v) {
    pedalValue = Math.max(0, Math.min(1, v));
    engine.pedal = pedalValue;
    const pc = Math.round(pedalValue * 100);
    pedals.forEach(p => {
      p.style.setProperty("--p", pedalValue);
      p.setAttribute("aria-valuenow", pc); p.setAttribute("aria-valuetext", pc + " %");
      p.querySelector(".pedal-pct").textContent = pc + " %";
    });
  }
  function setPedalEnabled(on) { pedals.forEach(p => p.setAttribute("aria-disabled", String(!on))); }
  function wirePedal(el) {
    pedals.add(el);
    const at = e => { const r = el.getBoundingClientRect(); return (e.clientX - r.left) / r.width; };
    el.addEventListener("pointerdown", e => {
      if (!engine.running) return;
      e.preventDefault(); el.setPointerCapture(e.pointerId); el.classList.add("on"); setPedal(at(e));
    });
    el.addEventListener("pointermove", e => { if (el.hasPointerCapture(e.pointerId)) setPedal(at(e)); });
    const lift = () => { el.classList.remove("on"); setPedal(0); };
    el.addEventListener("pointerup", lift); el.addEventListener("pointercancel", lift); el.addEventListener("lostpointercapture", lift);
    el.addEventListener("contextmenu", e => e.preventDefault());
    el.addEventListener("keydown", e => {            // keyboard: arrows open or close by steps
      if (!engine.running) return;
      if (e.key === "ArrowRight" || e.key === "ArrowUp") setPedal(pedalValue + 0.1);
      else if (e.key === "ArrowLeft" || e.key === "ArrowDown") setPedal(pedalValue - 0.1);
      else if (e.key === "Home") setPedal(0);
      else if (e.key === "End") setPedal(1);
      else return;
      e.preventDefault();
    });
    el.addEventListener("blur", () => { if (!el.classList.contains("on")) setPedal(0); });
  }
  wirePedal(bGas);

  // ---- Neutral (free revving) or driving through a 6-speed automatic, to hear the gear changes ----
  const modeBox = document.createElement("div");
  modeBox.className = "drive-mode";
  modeBox.innerHTML = `<div class="seg" role="group" aria-label="${T.modeLabel}"><button type="button" data-d="0" aria-pressed="true">${T.neutral}</button><button type="button" data-d="1" aria-pressed="false">${T.driving}</button>${P.drift ? `<button type="button" data-d="2" aria-pressed="false">${T.drift}</button>` : ""}</div><span class="gear-read" aria-live="polite">${T.gearN}</span>`;
  bGas.before(modeBox);
  const gearRead = modeBox.querySelector(".gear-read");
  const hintEl = bGas.parentElement.querySelector(".pedal-hint"), hint0 = hintEl ? hintEl.textContent : "";
  const gearText = () => engine.drive && engine.gear ? `${T.gearX(engine.gear)} · ${Math.round(engine.speed)}${T.kmh}` : T.gearN;
  function setDrive(mode) {                       // 0: neutral, 1: driving, 2: drifting (Silvia only)
    const on = mode > 0;
    engine.drift = mode === 2; engine.drive = on; engine.gear = on ? 1 : 0; engine.shiftT = 0;
    if (on && engine.running) engine.rpm = Math.max(engine.idle, Math.min(engine.rpm, 2500));
    modeBox.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.d) === mode)));
    rpm.disabled = on || !engine.running;
    if (hintEl) hintEl.textContent = mode === 2 ? T.driftHint : on ? T.driveHint(cfg.turbo && cfg.turbo !== "aucune") : hint0;
    document.querySelectorAll(".d-mode").forEach(b => { b.setAttribute("aria-pressed", String(on)); b.textContent = mode === 2 ? T.drift : T.driveShort; });
    gearRead.textContent = gearText();
  }
  modeBox.addEventListener("click", e => { const b = e.target.closest("button[data-d]"); if (b) setDrive(Number(b.dataset.d)); });
  let lastGear = "";
  engine.onTick(() => { const g = gearText(); if (g !== lastGear) { lastGear = g; gearRead.textContent = g; document.querySelectorAll(".d-gear").forEach(x => x.textContent = g); } });

  // Phones: a control bar fixed at the bottom while the 3D view is on screen, so you can rev
  // the engine and watch it at the same time.
  const stage = document.querySelector(".stage");
  if (stage && "IntersectionObserver" in window) {
    const dock = document.createElement("div");
    dock.className = "dock"; dock.hidden = true; dock.setAttribute("role", "group"); dock.setAttribute("aria-label", T.dock);
    dock.innerHTML = `<button type="button" class="btn d-start"></button><button type="button" class="btn ghost d-mode" aria-pressed="false">${T.driveShort}</button><div class="pedal d-gas" role="slider" tabindex="0" aria-label="${T.gas}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-disabled="true"><span class="pedal-fill"></span><span class="pedal-txt">${T.gasShort}</span><span class="pedal-pct">0 %</span></div><span class="d-read"><span class="d-rpm"></span><span class="d-gear">N</span></span>`;
    document.body.append(dock);
    const dStart = dock.querySelector(".d-start"), dGas = dock.querySelector(".d-gas"), dRpm = dock.querySelector(".d-rpm");
    wirePedal(dGas);
    const sync = () => { dStart.textContent = bStart.textContent; dGas.setAttribute("aria-disabled", bGas.getAttribute("aria-disabled")); };
    new MutationObserver(sync).observe(bStart, { childList: true, characterData: true, subtree: true });
    new MutationObserver(sync).observe(bGas, { attributes: true });
    new MutationObserver(() => { dRpm.textContent = read.textContent; }).observe(read, { childList: true, characterData: true, subtree: true });
    sync(); dRpm.textContent = read.textContent;
    dStart.onclick = () => bStart.click();
    dock.querySelector(".d-mode").onclick = () => setDrive(!engine.drive ? 1 : P.drift && !engine.drift ? 2 : 0);
    const small = matchMedia("(max-width: 900px)");
    let onScreen = false;
    const show = () => { dock.hidden = !(small.matches && onScreen); document.body.classList.toggle("has-dock", !dock.hidden); };
    new IntersectionObserver(es => { onScreen = es[0].isIntersecting; show(); }, { threshold: 0.35 }).observe(document.getElementById("engine"));
    small.addEventListener("change", show);
  }
  // Space: the foot goes down progressively while the key is held (a tap is a quick blip), and lifts on release.
  let spaceHeld = false, spaceT = 0;
  const pressStep = now => {
    if (!spaceHeld) return;
    const dt = spaceT ? (now - spaceT) / 1000 : 0; spaceT = now;
    setPedal(pedalValue + dt * 0.9);
    requestAnimationFrame(pressStep);
  };
  addEventListener("keydown", e => {
    if (e.code !== "Space" || !engine.running || e.target !== document.body) return;
    e.preventDefault();
    if (e.repeat || spaceHeld) return;
    spaceHeld = true; spaceT = 0; setPedal(Math.max(pedalValue, 0.08)); requestAnimationFrame(pressStep);
  });
  addEventListener("keyup", e => { if (e.code === "Space" && spaceHeld) { spaceHeld = false; setPedal(0); } });
  rpm.oninput = () => { engine.target = Number(rpm.value); targetRead.textContent = Number(rpm.value).toLocaleString(T.locale) + T.rpm; };

  // Source switches
  document.querySelectorAll(".switch[data-src]").forEach(sw => sw.onclick = () => {
    if (sw.disabled) return;
    const on = sw.getAttribute("aria-pressed") !== "true";
    sw.setAttribute("aria-pressed", on); sw.classList.toggle("on", on);
    engine.setEnabled(sw.dataset.src, on);
  });

  // Live oscilloscope per source
  const scopes = [...document.querySelectorAll("canvas[data-scope]")];
  const buf = new Float32Array(1024);
  engine.onTick(e => {
    setNeedle(e.rpm);
    moveParts(e.rpm);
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
  // A spacing given in words ("one combustion every half turn") needs no "firing order" label.
  const updateLab = () => {
    const L0 = FiringOrderAudio.layout(engine.cyl, LANG);
    const L = P.orderLabel && engine.cyl === P.stock.cyl ? Object.assign({}, L0, { order: P.orderLabel[LANG] }) : L0;
    $("lab-read").textContent = T.setup(L, T.names[engine.turboMode], T.names[engine.exhaustMode], P.rotary, /explosion|combustion/.test(L.order)) +
      (P.vtecAt ? (LANG === "en" ? ` · VTEC ${cfg.vtec ? "from about " + P.vtecAt.toLocaleString("en-US") + " rpm" : "off"}` : ` · VTEC ${cfg.vtec ? "dès environ " + P.vtecAt.toLocaleString("fr-FR") + " tr/min" : "désactivé"}`) : "") + (cfg.als ? " · anti-lag" : "");
  };
  updateLab();
  document.querySelectorAll(".seg[data-mod]").forEach(seg => seg.querySelectorAll("button").forEach(b => b.onclick = () => {
    seg.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", "false")); b.setAttribute("aria-pressed", "true");
    const v = /^\d+$/.test(b.dataset.v) ? Number(b.dataset.v) : b.dataset.v, m = seg.dataset.mod;
    if (m === "cyl") { engine.setCylinders(v); cfg.cyl = v; }
    if (m === "turbo") { engine.setTurbo(v); cfg.turbo = v; }
    if (m === "exhaust") { engine.setExhaust(v); cfg.exhaust = v; }
    if (m === "itb") { cfg.itb = v === "on"; engine.setItb(cfg.itb); }
    if (m === "als") { engine.setAls(v === "on"); cfg.als = v === "on"; }
    if (m === "vtec") { cfg.vtec = v === "on"; vtecSetting(); }
    updateLab(); drawEngine(); updatePhases();
  }));
})();

// Phones: keep the page short. Long lists start folded behind a button; the current engine is
// scrolled into view in the "switch engine" bar.
(function () {
  const en = document.documentElement.lang === "en";
  const sw = document.querySelector(".engine-switch");
  const cur = sw && sw.querySelector('[aria-current="page"]');
  if (!matchMedia("(max-width: 700px)").matches) return;
  if (cur) sw.scrollLeft = Math.max(0, cur.offsetLeft - 16);
  function fold(box, list, label) {
    if (!box || !list) return;
    const b = document.createElement("button");
    b.type = "button"; b.className = "fold-btn"; b.setAttribute("aria-expanded", "false");
    const set = open => {
      box.classList.toggle("folded", !open); b.setAttribute("aria-expanded", open ? "true" : "false");
      b.textContent = (open ? (en ? "Hide" : "Masquer") : label) + (open ? " ▴" : " ▾");
    };
    b.addEventListener("click", () => set(box.classList.contains("folded")));
    list.before(b); set(false);
  }
  const parts = document.querySelector(".panel .parts");
  if (parts) fold(parts.parentElement, parts, en ? `Show the ${parts.children.length} parts` : `Voir les ${parts.children.length} pièces`);
  const more = document.querySelector(".more");
  if (more) fold(more, more.querySelector("ul"), en ? `Show the ${more.querySelectorAll("li").length} facts` : `Voir les ${more.querySelectorAll("li").length} faits`);
  const papers = document.querySelector(".papers");
  if (papers) fold(papers, papers.querySelector(".lead"), en ? `Show the ${papers.querySelectorAll("li").length} papers` : `Voir les ${papers.querySelectorAll("li").length} articles`);
  const src = document.querySelector("#verdict p.sources");
  if (src) {
    const wrap = document.createElement("div"); wrap.className = "src-fold"; src.before(wrap); wrap.append(src);
    fold(wrap, src, en ? `Sources (${src.querySelectorAll("a").length})` : `Sources (${src.querySelectorAll("a").length})`);
  }
})();
