// Firing Order — Wankel rotary engine model (Mazda 13B-REW and its 3- and 4-rotor relatives).
// Same contract as FiringOrderIso.buildEngine: returns parts drawn through a drawer, for engine3d.js.
// x runs along the eccentric shaft; the housings are stacked along it like slices.
(function () {
  const { COL } = window.FiringOrderIso;
  const R = 10, E = 1.6;          // generating radius and eccentricity of the trochoid
  const CY = 0, CZ = 20;          // centre of the housings in the (y, z) plane

  // Epitrochoid: the "fat figure of eight" bore of a rotor housing (long axis vertical).
  function trochoid(r, e, n) {
    const pts = [];
    for (let i = 0; i < n; i++) {
      const t = i / n * 2 * Math.PI;
      pts.push([CY + e * Math.sin(3 * t) + r * Math.sin(t), CZ + e * Math.cos(3 * t) + r * Math.cos(t)]);
    }
    return pts;
  }
  // Rotor: triangle with bulging flanks; its three tips carry the apex seals.
  function rotorShape(r, turn) {
    const tips = [0, 1, 2].map(k => { const a = turn + k * 2 * Math.PI / 3; return [CY + r * Math.sin(a), CZ + r * Math.cos(a)]; });
    const pts = [];
    for (let k = 0; k < 3; k++) {
      const A = tips[k], B = tips[(k + 1) % 3];
      const m = turn + (k + 0.5) * 2 * Math.PI / 3, C = [CY + r * 0.82 * Math.sin(m), CZ + r * 0.82 * Math.cos(m)];
      for (let i = 0; i < 6; i++) {
        const t = i / 6, u = 1 - t;
        pts.push([u * u * A[0] + 2 * u * t * C[0] + t * t * B[0], u * u * A[1] + 2 * u * t * C[1] + t * t * B[1]]);
      }
    }
    return pts;
  }

  function buildRotary(dr, cfg) {
    const n = Number(String(cfg.cyl || "r2").slice(1)) || 2;
    const T_SIDE = 3, T_ROTOR = 6, GAP = 7;              // slab thicknesses, explode spacing along x
    const outer = trochoid(R + 3, E, 48), bore = R + 0.2;
    // Slab stack along x: front housing, then [rotor housing, intermediate] × n, the last one is the rear housing.
    const slabs = []; let x = 3, k = 0;
    slabs.push({ kind: "front", x, w: T_SIDE, k: k++ }); x += T_SIDE;
    for (let i = 0; i < n; i++) {
      slabs.push({ kind: "rotor", x, w: T_ROTOR, k: k++, i }); x += T_ROTOR;
      slabs.push({ kind: i < n - 1 ? "mid" : "rear", x, w: T_SIDE, k: k++ }); x += T_SIDE;
    }
    const L = x, mid = (k - 1) / 2;
    const shiftOf = s => [(s.k - mid) * GAP, 0, 0];
    const slabsOf = kind => slabs.filter(s => s.kind === kind);
    const parts = [];
    const shifted = (g, s, fn) => { g.spread = shiftOf(s); fn(); g.spread = null; };
    const yS = CY - (R + 3), yE = CY + (R + 3); // housing faces: spark plug side (y-) and exhaust side (y+)

    parts.push({ id: 8, dz: -34, call: { side: "l", at: [6, yE - 4, 2] },
      draw: g => dr.box(g, 4, yS + 4, 0, L - 4, (yE - yS) - 8, 5, COL.dark) });

    parts.push({ id: 7, dz: -30, inner: true, call: { side: "r", at: [L + 2, CY, CZ] }, draw: g => {
      // The shaft is drawn in sections between the lobes, so it never runs through them.
      const lobes = slabsOf("rotor").map(s => [s.x + 1, s.x + s.w - 1]);
      let x0 = -1;
      lobes.forEach(([a, b]) => { if (a > x0) dr.cylX(g, CY, CZ, x0, a - x0, 1.7, COL.alu); x0 = b; });
      if (L + 3 > x0) dr.cylX(g, CY, CZ, x0, L + 3 - x0, 1.7, COL.alu);
      slabsOf("rotor").forEach(s => {
        g.anim = { type: "lobe", cyl: s.i + 1, home: [CY + (s.i % 2 ? -E : E), CZ], centre: [CY, CZ], e: E };  // circles the shaft
        dr.cylX(g, CY + (s.i % 2 ? -E : E), CZ, s.x + 1, s.w - 2, 4.2, COL.iron);
      });
      g.anim = null;
    } });

    parts.push({ id: 2, call: { side: "l", at: [3, yE, CZ + 8], spread: shiftOf(slabsOf("front")[0]) },
      draw: g => slabsOf("front").forEach(s => shifted(g, s, () => dr.prismX(g, outer, s.x, s.w, COL.iron))) });
    parts.push({ id: 3, call: { side: "r", at: [slabsOf("rotor")[0].x + 3, yE, CZ - 6], spread: shiftOf(slabsOf("rotor")[0]) },
      draw: g => slabsOf("rotor").forEach(s => shifted(g, s, () => dr.prismX(g, outer, s.x, s.w, COL.alu))) });
    if (n > 1 && slabsOf("mid").length)
      parts.push({ id: 5, call: { side: "l", at: [slabsOf("mid")[0].x + 1, yE, CZ + 10], spread: shiftOf(slabsOf("mid")[0]) },
        draw: g => slabsOf("mid").forEach(s => shifted(g, s, () => dr.prismX(g, outer, s.x, s.w, COL.iron))) });
    parts.push({ id: 6, call: { side: "r", at: [L, yE, CZ + 6], spread: shiftOf(slabsOf("rear")[0]) },
      draw: g => slabsOf("rear").forEach(s => shifted(g, s, () => dr.prismX(g, outer, s.x, s.w, COL.iron))) });

    // Rotors come up out of their housings when exploded.
    parts.push({ id: 4, dz: 30, inner: true, call: { side: "r", at: [slabsOf("rotor")[0].x + 3, CY, CZ + bore - 1], spread: shiftOf(slabsOf("rotor")[0]) }, draw: g => {
      slabsOf("rotor").forEach(s => shifted(g, s, () => {
        g.anim = { type: "rotor", cyl: s.i + 1, centre: [CY, CZ], e: E };   // orbits the shaft, turning at a third of its speed
        dr.prismX(g, rotorShape(bore - 0.6, s.i * Math.PI / 3), s.x + 0.6, s.w - 1.2, COL.red);
        g.anim = null;
      }));
    } });

    // Front pulley (drives the accessories; there is no timing belt on a rotary).
    // The pulley is pushed out past the front housing, however many rotors the stack has.
    parts.push({ id: 1, dx: -(mid * GAP + 1), call: { side: "l", at: [-2, CY, CZ + 6] }, draw: g => {
      dr.cylX(g, CY, CZ, -3, 3, 6.5, COL.black);
      dr.cylX(g, CY, CZ, -4.5, 1.5, 2.2, COL.alu);
    } });

    // Intake on top: plenum and one runner per side housing (rotaries breathe through side ports).
    parts.push({ id: 9, dz: 52, call: { side: "l", at: [4, CY, CZ + R + 14] }, draw: g => {
      const top = CZ + R + 3 + E + 0.2;                    // runners sit on top of the housings, not inside them
      slabs.filter(s => s.kind !== "rotor").forEach(s => dr.box(g, s.x + 0.5, CY - 2, top, s.w - 1, 4, CZ + R + 8 - top, COL.dark));
      dr.box(g, 2, CY - 5, CZ + R + 8, L - 2, 10, 5, COL.alu);
    } });

    // Exhaust: one peripheral port per rotor housing, manifold and turbos on the y+ side.
    const nT = cfg.turbo === "biseq" ? 2 : cfg.turbo === "simple" ? 1 : 0;
    parts.push({ id: 10, dy: 30, call: { side: "r", at: [nT ? L * 0.35 : L * 0.5, yE + 8, nT ? 17 : CZ - 2] }, draw: g => {
      slabsOf("rotor").forEach(s => dr.box(g, s.x + 1, yE - 1, CZ - 4, s.w - 2, 4, 4, COL.dark));
      dr.box(g, 2, yE + 3, CZ - 5, L - 4, 3, 6, COL.dark);
      // turbos stand clear of the collector pipe (it ends at yE + 6)
      if (nT === 2) { dr.cyl(g, L * 0.3, yE + 10.6, 9, 4.2, 10, COL.iron, "#ffc400"); dr.cyl(g, L * 0.72, yE + 10.6, 9, 4.2, 10, COL.iron, "#ffc400"); }
      if (nT === 1) dr.cyl(g, L * 0.5, yE + 12.2, 7, 5.8, 12, COL.iron, "#ffc400");
    } });

    // Two spark plugs per rotor (leading and trailing), on the y- side.
    parts.push({ id: 11, dy: -18, call: { side: "l", at: [slabsOf("rotor")[0].x + 3, yS - 3, CZ + 3] }, draw: g => {
      slabsOf("rotor").forEach(s => {
        g.anim = { type: "spark", cyl: s.i + 1 };                          // lights up when its rotor fires
        dr.box(g, s.x + 2, yS - 4, CZ + 2, 2, 5, 2, COL.black);
        dr.box(g, s.x + 2, yS - 4, CZ - 4, 2, 5, 2, COL.black);
        g.anim = null;
      });
    } });

    parts.push({ id: 12, dy: 48, dz: -8, call: { side: "l", at: [4, yE + 17, 5] }, draw: g => {
      const ex = cfg.exhaust || "origine";
      // The pipe stops where the muffler starts and starts again where it ends, so the two never overlap
      // (a pipe running through a box can't be drawn in a fixed order from every angle).
      const pipe = (x0, x1, y, z, s, gap) => {
        if (!gap) return dr.box(g, x0, y, z, x1 - x0, s, s, COL.dark);
        if (gap[0] > x0) dr.box(g, x0, y, z, gap[0] - x0, s, s, COL.dark);
        if (x1 > gap[1]) dr.box(g, gap[1], y, z, x1 - gap[1], s, s, COL.dark);
      };
      const muff = ex === "origine" ? [L * 0.35, L * 0.85] : ex === "sport" ? [L * 0.5, L * 0.8] : null;
      pipe(2, L + 8, yE + 15, 3, 3, muff);
      if (ex === "origine") dr.box(g, L * 0.35, yE + 12, 0, L * 0.5, 9, 9, COL.iron);
      if (ex === "sport") dr.box(g, L * 0.5, yE + 13, 1, L * 0.3, 7, 7, COL.alu);
    } });

    return parts;
  }

  function rotaryNames(cfg, lang) {
    const n = Number(String(cfg.cyl || "r2").slice(1)) || 2, nT = cfg.turbo === "biseq" ? 2 : cfg.turbo === "simple" ? 1 : 0;
    const en = lang === "en";
    const names = en ? {
      1: "Front pulley", 2: "Front side housing", 3: `Rotor housings (trochoid) ×${n}`, 4: `Rotors ×${n}, with apex seals`,
      5: n > 2 ? `Intermediate housings ×${n - 1}` : "Intermediate housing", 6: "Rear side housing", 7: "Eccentric shaft",
      8: "Oil pan", 9: "Intake manifold", 10: nT === 2 ? "Manifold and 2 turbos" : nT === 1 ? "Manifold and 1 turbo" : "Exhaust manifold",
      11: `Spark plugs ×${2 * n} (leading and trailing)`, 12: cfg.exhaust === "droit" ? "Straight-pipe exhaust" : cfg.exhaust === "sport" ? "Sport exhaust" : "Exhaust and muffler",
    } : {
      1: "Poulie avant", 2: "Carter latéral avant", 3: `Carters de rotor (trochoïdes) ×${n}`, 4: `Rotors ×${n}, avec joints d'apex`,
      5: n > 2 ? `Carters intermédiaires ×${n - 1}` : "Carter intermédiaire", 6: "Carter latéral arrière", 7: "Arbre excentrique",
      8: "Carter d'huile", 9: "Collecteur d'admission", 10: nT === 2 ? "Collecteur et 2 turbos" : nT === 1 ? "Collecteur et 1 turbo" : "Collecteur d'échappement",
      11: `Bougies ×${2 * n} (avance et retard)`, 12: cfg.exhaust === "droit" ? "Échappement droit" : cfg.exhaust === "sport" ? "Échappement sport" : "Échappement et silencieux",
    };
    return names;
  }

  window.FiringOrderRotary = { buildRotary, rotaryNames };
})();
