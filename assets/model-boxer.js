// Firing Order — "boxer" model: flat-four (Subaru EJ20) and flat-six (Porsche). Same contract as FiringOrderIso.buildEngine.
// x runs along the crank; the cylinders lie flat on each side (y+ right bank, y- left bank); z is up.
// Subaru numbering: cylinders 1 and 3 on the right bank, 2 and 4 on the left; firing order 1-3-2-4.
(function () {
  const { COL } = window.FiringOrderIso;
  const Z = 15;                                           // crank height
  const FOUR = { L: 34, CYL: [{ n: 1, x: 8, side: 1 }, { n: 2, x: 12, side: -1 }, { n: 3, x: 22, side: 1 }, { n: 4, x: 26, side: -1 }] };
  // Flat-six, cfg.cyl "b6": cylinders 1-3 on one bank, 4-6 on the other.
  // Air-cooled flat-four (Volkswagen Beetle, cfg.cyl "b4a"): cylinders 1 and 2 on the right, 3 and 4 on the left (VW numbering).
  const AIR = { L: 34, CYL: [{ n: 1, x: 8, side: 1 }, { n: 3, x: 12, side: -1 }, { n: 2, x: 22, side: 1 }, { n: 4, x: 26, side: -1 }] };
  const SIX = { L: 48, CYL: [1, 2, 3, 4, 5, 6].map(n => ({ n, x: 8 + ((n - 1) % 3) * 14 + (n > 3 ? 4 : 0), side: n > 3 ? -1 : 1 })) };
  const turbos = cfg => cfg.turbo === "biseq" || cfg.turbo === "bi" ? 2 : cfg.turbo === "simple" ? 1 : 0;

  function buildBoxer(dr, cfg) {
    const six = cfg.cyl === "b6", air = cfg.cyl === "b4a", { L, CYL } = six ? SIX : air ? AIR : FOUR;
    const unequal = cfg.cyl === "b4", nT = turbos(cfg);
    const parts = [];
    const side = (g, s, spread, fn) => { g.spread = spread.map(v => v * s); fn(); g.spread = null; };

    parts.push({ id: 7, dz: -26, call: { side: "l", at: [6, -7, 2] }, draw: g => dr.box(g, 4, -8, 0, L - 8, 16, 5, COL.dark) });

    parts.push({ id: 6, dz: -14, inner: true, call: { side: "r", at: [L - 3, 0, Z] }, draw: g => {
      g.anim = { type: "spin", axis: [0, Z] };
      const n = CYL.length, pitch = (L - 3.6) / n;
      for (let i = 0; i <= n; i++) dr.box(g, 1 + i * pitch, -1.5, Z - 1.5, 2.6, 3, 3, COL.alu);
      for (let i = 0; i < n; i++) dr.box(g, 3.6 + i * pitch, -3, Z - 3.5, pitch - 2.6, 6, 7, COL.iron);
      g.anim = null;
    } });

    // Water-cooled: one block. Air-cooled: a narrow crankcase, and each cylinder a separate finned barrel.
    if (!air) parts.push({ id: 5, call: { side: "l", at: [2, -16, 18] }, draw: g => dr.box(g, 0, -16, 7, L, 32, 16, COL.alu) });
    else {
      parts.push({ id: 5, call: { side: "l", at: [2, -9, 18] }, draw: g => dr.box(g, 0, -9, 7, L, 18, 16, COL.alu) });
      parts.push({ id: 14, call: { side: "l", at: [8, -16, Z + 6], spread: [0, -20, 0] }, draw: g => {
        CYL.forEach(c => side(g, c.side, [0, 20, 0], () => {
          const y0 = c.side > 0 ? 9 : -16;
          // Barrel and cooling fins in slices along the cylinder, so no two shapes go through each other.
          [[0, 1, 4.4], [1, 0.8, 5.8], [1.8, 1.4, 4.4], [3.2, 0.8, 5.8], [4, 1.4, 4.4], [5.4, 0.8, 5.8], [6.2, 0.8, 4.4]]
            .forEach(([o, w, r]) => dr.cylY(g, c.x, Z, y0 + o, w, r, r > 5 ? COL.dark : COL.iron));
        }));
      } });
    }

    // Pistons lie flat and face each other; they slide outward when exploded.
    parts.push({ id: 4, inner: true, call: { side: "r", at: [8, 15, Z + 3], spread: [0, 14, 0] }, draw: g => {
      CYL.forEach(c => side(g, c.side, [0, 14, 0], () => {
        g.anim = { type: "pistonY", cyl: c.n, dir: c.side };
        dr.cylY(g, c.x, Z, c.side > 0 ? 9 : -15, 6, air ? 3.2 : 3.6, COL.alu);
        g.anim = null;
      }));
    } });

    // One cylinder head and one cam cover on each side.
    parts.push({ id: 3, call: { side: "r", at: [L - 4, 23, 20], spread: [0, 26, 0] }, draw: g => {
      side(g, 1, [0, 26, 0], () => dr.box(g, 0, 16, 7, L, 7, 16, COL.alu));
      side(g, -1, [0, 26, 0], () => dr.box(g, 0, -23, 7, L, 7, 16, COL.alu));
    } });
    parts.push({ id: 1, call: { side: "r", at: [L - 4, 26, 14], spread: [0, 40, 0] }, draw: g => {
      side(g, 1, [0, 40, 0], () => dr.box(g, 1, 23, 9, L - 2, 3, 12, COL.red));
      side(g, -1, [0, 40, 0], () => dr.box(g, 1, -26, 9, L - 2, 3, 12, COL.red));
    } });
    parts.push({ id: 2, dz: 16, call: { side: "l", at: [6, -21, 26], spread: [0, -26, 0] }, draw: g => {
      CYL.forEach(c => side(g, c.side, [0, 26, 0], () => {
        g.anim = { type: "spark", cyl: c.n };
        dr.box(g, c.x - 2, c.side > 0 ? 17 : -21, 23, 4, 4, 3.5, COL.black);
        g.anim = null;
      }));
    } });

    if (!air) {
      // Timing belt at the front (it drives four camshafts, two per head).
      parts.push({ id: 9, dx: -18, call: { side: "l", at: [-3, 0, 22] }, draw: g => dr.box(g, -3, -24, 7, 3, 48, 18, COL.black) });
      // Intake manifold on top, between the heads.
      parts.push({ id: 11, dz: 34, call: { side: "l", at: [4, -6, 27] }, draw: g => dr.box(g, 4, -6, 23, L - 8, 12, 5, COL.alu) });
    } else {
      // One camshaft in the crankcase, gear-driven: the valves are worked by pushrods, in tubes under the cylinders.
      parts.push({ id: 9, dz: -10, call: { side: "l", at: [10, -14, Z - 7], spread: [0, -20, 0] }, draw: g => {
        CYL.forEach(c => side(g, c.side, [0, 20, 0], () => {
          const y0 = c.side > 0 ? 9 : -16;
          dr.cylY(g, c.x - 1.6, Z - 6.6, y0, 7, 0.6, COL.alu);
          dr.cylY(g, c.x + 1.6, Z - 6.6, y0, 7, 0.6, COL.alu);
        }));
      } });
      // A single carburettor in the middle, a long manifold to each head.
      parts.push({ id: 11, dz: 40, call: { side: "l", at: [L / 2 - 2, -12, 25] }, draw: g => {
        dr.box(g, L / 2 - 2, -20, 23, 4, 40, 2.5, COL.alu);
        dr.cyl(g, L / 2, 0, 25.5, 2.6, 4, COL.iron, "#ffc400");
      } });
      // Cooling: the fan housing covers the cylinders; the fan turns with the generator, driven by a belt from the crank.
      parts.push({ id: 12, dz: 64, call: { side: "r", at: [L - 6, 10, 39] }, draw: g => {
        dr.box(g, 3, -19, 31, L - 6, 38, 6, COL.red);
        g.anim = { type: "spin", axis: [0, 41], rate: 1.8 };
        dr.cylX(g, 0, 41, L - 3, 3, 7, COL.dark);
        g.anim = null;
        dr.cylX(g, 0, 41, 2, L - 5, 3, COL.black);
      } });
    }

    // Top-mount intercooler (turbo versions): fed through the hood scoop.
    if (nT && !six && !air) parts.push({ id: 13, dz: 52, call: { side: "r", at: [L - 4, 6, 34] }, draw: g => {
      dr.box(g, 2, -10, 31, L - 4, 20, 3, COL.iron);
      dr.box(g, 4, -8, 34, L - 8, 16, 0.6, COL.dark);
    } });

    // Exhaust manifold under the engine: unequal lengths give the rumble, equal lengths a smooth hum.
    // Exhaust headers run under the engine, below the oil pan. Each cylinder's pipe drops sideways,
    // then runs back to the collector in its own lane, under the others, so no two pipes cross.
    parts.push({ id: 8, dz: -14, call: { side: "l", at: [8, -18, -2] }, draw: g => {
      const collector = six ? L * 0.88 : unequal ? L * 0.78 : L * 0.5;
      CYL.forEach(c => {
        const y = c.side > 0 ? 0 : -18;
        dr.box(g, c.x - 1.5, y, -4, 3, 18, 3, COL.dark);
        const k = six ? (c.n - 1) % 3 : c.x > L / 2 ? 1 : 0;              // place in its bank, front to back
        const lane = c.side > 0 ? 1 + 2 * k : -2.4 - 2 * k;
        const x0 = Math.min(c.x, collector), x1 = Math.max(c.x, collector);
        dr.box(g, x0, lane, -6.4, x1 - x0 + 1.5, 1.4, 2.2, COL.dark);
      });
      if (nT >= 1) dr.cyl(g, L + 5, 9, 6, 4.2, 10, COL.iron, "#ffc400");
      if (nT === 2) dr.cyl(g, L + 5, -9, 6, 4.2, 10, COL.iron, "#ffc400");
    } });

    parts.push({ id: 10, dz: -32, call: { side: "r", at: [L + 14, -4, -2] }, draw: g => {
      const ex = cfg.exhaust || "origine";
      // The pipe stops where the muffler starts and starts again where it ends, so the two never overlap
      // (a pipe running through a box can't be drawn in a fixed order from every angle).
      const pipe = (x0, x1, y, z, s, gap) => {
        if (!gap) return dr.box(g, x0, y, z, x1 - x0, s, s, COL.dark);
        if (gap[0] > x0) dr.box(g, x0, y, z, gap[0] - x0, s, s, COL.dark);
        if (x1 > gap[1]) dr.box(g, gap[1], y, z, x1 - gap[1], s, s, COL.dark);
      };
      const muff = ex === "origine" ? [L, L * 1.5] : ex === "sport" ? [L * 1.1, L * 1.4] : null;
      pipe(six ? L * 0.93 : L * 0.84, L * 1.6 + 4, -5, -3, 3, muff);           // starts after the headers' collector
      if (ex === "origine") dr.box(g, L, -8, -6, L * 0.5, 9, 9, COL.iron);
      if (ex === "sport") dr.box(g, L * 1.1, -7, -5, L * 0.3, 7, 7, COL.alu);
    } });

    return parts;
  }

  function boxerNames(cfg, lang) {
    const unequal = cfg.cyl === "b4", nT = turbos(cfg), n = cfg.cyl === "b6" ? 6 : 4;
    const en = lang === "en";
    const names = en ? {
      1: "Valve covers ×2 (one per side)", 2: `Ignition coils ×${n}`, 3: "Cylinder heads ×2 (one per side)", 4: `Pistons and rods ×${n}, lying flat`,
      5: "Flat crankcase", 6: "Crankshaft, 5 main bearings", 7: "Oil pan",
      8: `${unequal ? "Unequal-length" : "Equal-length"} exhaust manifold${nT === 2 ? " and 2 turbos" : nT === 1 ? " and turbo" : ""}`,
      9: "Timing belt (4 camshafts)", 10: cfg.exhaust === "droit" ? "Straight-pipe exhaust" : cfg.exhaust === "sport" ? "Sport exhaust" : "Exhaust and muffler",
      11: "Intake manifold",
    } : {
      1: "Couvre-culasses ×2 (un par côté)", 2: `Bobines d'allumage ×${n}`, 3: "Culasses ×2 (une par côté)", 4: `Pistons et bielles ×${n}, à plat`,
      5: "Carter-cylindres à plat", 6: "Vilebrequin, 5 paliers", 7: "Carter d'huile",
      8: `Collecteur à longueurs ${unequal ? "inégales" : "égales"}${nT === 2 ? " et 2 turbos" : nT === 1 ? " et turbo" : ""}`,
      9: "Distribution par courroie (4 arbres à cames)", 10: cfg.exhaust === "droit" ? "Échappement droit" : cfg.exhaust === "sport" ? "Échappement sport" : "Échappement et silencieux",
      11: "Collecteur d'admission",
    };
    if (n === 6) Object.assign(names, en ? { 6: "Crankshaft", 8: `Exhaust headers, one set per side${nT ? ` and ${nT} turbo${nT > 1 ? "s" : ""}` : ""}` } : { 6: "Vilebrequin", 8: `Collecteurs d'échappement, un par côté${nT ? ` et ${nT} turbo${nT > 1 ? "s" : ""}` : ""}` });
    if (cfg.cyl === "b4a") Object.assign(names, en
      ? { 1: "Valve covers ×2 (one per side)", 2: "Spark plugs ×4", 3: "Cylinder heads ×2", 5: "Crankcase", 6: "Crankshaft", 8: `Exhaust under the engine${nT ? (nT === 2 ? " and 2 turbos" : " and turbo") : ""}`,
          9: "Central camshaft and pushrods", 11: "Carburettor and intake manifolds", 12: "Cooling fan and housing", 14: "Finned cylinders ×4" }
      : { 1: "Couvre-culbuteurs ×2 (un par côté)", 2: "Bougies ×4", 3: "Culasses ×2", 5: "Carter moteur", 6: "Vilebrequin", 8: `Échappement sous le moteur${nT ? (nT === 2 ? " et 2 turbos" : " et turbo") : ""}`,
          9: "Arbre à cames central et tiges de culbuteurs", 11: "Carburateur et pipes d'admission", 12: "Turbine de refroidissement et carénage", 14: "Cylindres à ailettes ×4" });
    if (nT && n === 4 && cfg.cyl !== "b4a") names[13] = en ? "Top-mount intercooler" : "Échangeur sur le dessus (intercooler)";
    return names;
  }

  window.FiringOrderBoxer = { buildBoxer, boxerNames };
})();
