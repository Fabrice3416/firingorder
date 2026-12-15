// Firing Order — flat isometric engine drawing (SVG, no libraries).
// World units: x along the crank, y across the engine, z up.
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const C = Math.cos(Math.PI / 6);
  const INK = "#111316";

  const COL = {
    iron:  ["#cfd3d8", "#a4aab2", "#7a8089"],
    alu:   ["#f1f3f5", "#c6cbd1", "#9aa1a9"],
    red:   ["#ffd23f", "#f0b400", "#b88a00"],
    black: ["#474b51", "#2b2e33", "#1a1c1f"],
    dark:  ["#8a9098", "#676d75", "#4f545b"],
  };

  function makeProjector(s) {
    return (x, y, z) => [(x - y) * C * s, (x + y) * 0.5 * s - z * s];
  }

  function el(tag, attrs, parent) {
    const n = document.createElementNS(NS, tag);
    for (const k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  function poly(P, pts, fill, g) {
    el("polygon", {
      points: pts.map(p => P(...p).map(v => v.toFixed(1)).join(",")).join(" "),
      fill, stroke: INK, "stroke-width": 1.4, "stroke-linejoin": "round",
    }, g);
  }

  // Box: top, front-left (y+d face), front-right (x+w face).
  function box(P, g, x, y, z, w, d, h, c) {
    poly(P, [[x, y, z + h], [x + w, y, z + h], [x + w, y + d, z + h], [x, y + d, z + h]], c[0], g);
    poly(P, [[x, y + d, z], [x + w, y + d, z], [x + w, y + d, z + h], [x, y + d, z + h]], c[1], g);
    poly(P, [[x + w, y, z], [x + w, y + d, z], [x + w, y + d, z + h], [x + w, y, z + h]], c[2], g);
  }

  // Vertical cylinder seen in isometric.
  function cyl(P, s, g, cx, cy, z, r, h, c, ring) {
    const rx = r * Math.SQRT2 * C * s, ry = r * Math.SQRT2 * 0.5 * s;
    const [bx, by] = P(cx, cy, z), [tx, ty] = P(cx, cy, z + h);
    el("path", {
      d: `M${bx - rx},${by} A${rx},${ry} 0 0 0 ${bx + rx},${by} L${tx + rx},${ty} A${rx},${ry} 0 0 1 ${tx - rx},${ty} Z`,
      fill: c[1], stroke: INK, "stroke-width": 1.4,
    }, g);
    el("ellipse", { cx: tx, cy: ty, rx, ry, fill: c[0], stroke: INK, "stroke-width": 1.4 }, g);
    if (ring) el("ellipse", { cx: tx, cy: ty, rx: rx * 0.55, ry: ry * 0.55, fill: ring, stroke: INK, "stroke-width": 1.4 }, g);
  }

  const count = c => c === "w16" ? 16 : c === "v6" ? 6 : c === "v8f" ? 8 : c === "d4" ? 4 : (c || 6);   // number of cylinders
  const isV = c => c === "v6" || count(c) >= 8;

  // Configurable engine, parts listed back to front.
  // cfg: { cyl: 4 | 6 | 8, turbo: "aucune" | "simple" | "biseq", exhaust: "origine" | "sport" | "droit" }
  // dr = drawer: { box(g, x, y, z, w, d, h, colors), cyl(g, cx, cy, z, r, h, colors, ring) }.
  // The SVG view draws with it; the 3D view collects the same shapes as polygons.
  function buildEngine(dr, cfg) {
    const cylN = count(cfg.cyl), V = isV(cfg.cyl);   // "v6": V6, "v8f": flat-plane V8, "d4": inline-4 diesel, 10: V10, "w16": two narrow-angle V8s in a V
    const w16 = cfg.cyl === "w16";
    const L = cylN === 3 ? 33 : cylN === 4 ? 42 : cylN === 5 ? 51 : cylN === 10 ? 57 : V && cylN === 6 ? 36 : V ? 46 : 60;     // length along the crank
    const W = w16 ? 40 : V ? 30 : 20;                        // width across the engine
    const perBank = V ? cylN / 2 : cylN;
    const perRow = w16 ? 4 : perBank;
    const step = w16 ? 9.6 : (L - 12) / Math.max(1, perBank - 1);
    const rows = w16 ? [5, 11, W - 11, W - 5] : V ? [7, W - 7] : [W / 2];        // piston rows: one per bank, two staggered ones on a W16
    const shift = r => w16 ? (r % 2) * 4.8 : V && r ? 3 : 0;                      // how far each row is offset along the crank
    const num = (r, i) => w16 ? (r > 1 ? 8 : 0) + 2 * i + 1 + r % 2 : V ? 2 * i + 1 + r : i + 1;   // cylinder number, as used by phaseOrder
    const banks = w16 ? [[0, 16], [W - 16, 16]] : V ? [[0, 12], [W - 12, 12]] : [[0, W]]; // [y, width] of each head
    const parts = [];

    parts.push({ id: 7, dz: -34, call: { side: "l", at: [6, W - 3, 3] },
      draw: g => dr.box(g, 4, 3, 0, L - 8, W - 6, 6, COL.dark) });

    const throws = perBank;
    const tp = (L - 6) / throws;
    parts.push({ id: 6, dz: -17, inner: true, call: { side: "r", at: [L - 4, W / 2, 14] }, draw: g => {
      g.anim = { type: "spin", axis: [W / 2, 10.5] };                  // turns around its own axis
      for (let i = 0; i <= throws; i++) dr.box(g, 2 + i * tp, W / 2 - 1.5, 9, 2.6, 3, 3, COL.alu);
      for (let i = 0; i < throws; i++) dr.box(g, 4.6 + i * tp, W / 2 - 3, 7, tp - 2.6, 6, 7, COL.iron);
      g.anim = null;
    } });

    parts.push({ id: 5, call: { side: "l", at: [2, W, 20] },
      draw: g => dr.box(g, 0, 0, 6, L, W, 22, COL.iron) });

    parts.push({ id: 4, dz: 16, inner: true, call: { side: "l", at: [6, rows[rows.length - 1], 28] }, draw: g => {
      rows.forEach((y, r) => {
        for (let i = 0; i < perRow; i++) {
          g.anim = { type: "piston", cyl: num(r, i) };   // moves with the crank (3D view)
          dr.cyl(g, 6 + i * step + shift(r), y, 20, w16 ? 2.7 : V ? 3.4 : 3.7, 8, COL.alu);
        }
      });
      g.anim = null;
    } });

    parts.push({ id: 3, dz: 34, call: { side: "r", at: [L - 5, W / 2, 36] }, draw: g => {
      banks.forEach(([y, w]) => dr.box(g, 0, y, 28, L, w, 8, COL.alu));
      if (V) dr.box(g, 4, banks[0][1], 30, L - 8, W - 2 * banks[0][1], 7, COL.dark); // intake in the valley
    } });

    parts.push({ id: 9, dx: 22, call: { side: "r", at: [L + 3, W / 2, 30] },
      draw: g => dr.box(g, L, 2, 8, 3, W - 4, 28, COL.black) });

    // Exhaust line: pipe + silencer, shape set by cfg.exhaust
    parts.push({ id: 10, dy: 44, dz: -6, call: { side: "l", at: [4, W + 13, 6] }, draw: g => {
      const ex = cfg.exhaust || "origine";
      // The pipe stops where the muffler starts and starts again where it ends, so the two never overlap
      // (a pipe running through a box can't be drawn in a fixed order from every angle).
      const pipe = (x0, x1, y, z, s, gap) => {
        if (!gap) return dr.box(g, x0, y, z, x1 - x0, s, s, COL.dark);
        if (gap[0] > x0) dr.box(g, x0, y, z, gap[0] - x0, s, s, COL.dark);
        if (x1 > gap[1]) dr.box(g, gap[1], y, z, x1 - gap[1], s, s, COL.dark);
      };
      const muff = ex === "origine" ? [L * 0.3, L * 0.72] : ex === "sport" ? [L * 0.45, L * 0.69] : null;
      pipe(2, L - 2, W + 11, 4, 3, muff);
      if (ex === "origine") dr.box(g, L * 0.3, W + 8, 1, L * 0.42, 9, 9, COL.iron);
      if (ex === "sport") dr.box(g, L * 0.45, W + 9, 2, L * 0.24, 7, 7, COL.alu);
      dr.cyl(g, 3, W + 12.5, 7, 2.2, 1.5, COL.black);
    } });

    // Belt-driven supercharger: on top of the V on a V8, on the intake side of an inline engine.
    if (cfg.turbo === "compresseur") {
      parts.push(V
        ? { id: 11, dz: 86, call: { side: "r", at: [L - 8, W / 2, 46] }, draw: g => {
            dr.box(g, 6, 10.5, 37, L - 12, W - 21, 8, COL.alu);            // between the valve covers, never through them
            dr.box(g, 8, 12, 45, L - 16, W - 24, 2, COL.red);
            if (dr.cylX) dr.cylX(g, W / 2, 41, -3, 9, 3.2, COL.black);
          } }
        : { id: 11, dy: -22, call: { side: "l", at: [10, -6, 27] }, draw: g => {
            dr.box(g, 8, -9, 22, L - 16, 6, 9, COL.alu);
            dr.box(g, 8, -10, 30, L - 16, 1, 1, COL.red);
          } });
    }

    // Individual throttle bodies, one throttle and trumpet per cylinder: on the intake side of an inline
    // engine (RB26DETT), down in the valley of a V engine (Lexus LFA).
    if (cfg.itb) parts.push(V
      ? { id: 12, dz: 48, call: { side: "r", at: [L - 6, W / 2, 43] }, draw: g => {
          rows.forEach((y, r) => {
            for (let i = 0; i < perBank; i++) {
              const x = 6 + i * step + (r ? 3 : 0), yy = W / 2 + (r ? 1.6 : -1.6);
              dr.box(g, x - 1.3, yy - 1.3, 37.2, 2.6, 2.6, 2.8, COL.dark);
              dr.cyl(g, x, yy, 40, 1.4, 3, COL.alu, "#ffc400");
            }
          });
        } }
      : { id: 12, dy: -20, call: { side: "l", at: [6, -5, 31] }, draw: g => {
          for (let i = 0; i < perBank; i++) {
            const x = 6 + i * step;
            dr.box(g, x - 2, -5, 25, 4, 4, 5, COL.dark);
            dr.cyl(g, x, -3, 30, 1.9, 3.5, COL.alu, "#ffc400");
          }
        } });

    // Two balance shafts inside the block of an inline-4, at different heights, turning twice as fast as the
    // crank in opposite directions. Each carries its weight off-centre.
    if (cfg.balance && cylN === 4) parts.push({ id: 13, inner: true, call: { side: "r", at: [L - 4, -17.5, 22] }, draw: g => {
      [[2.5, 22, -2, -20], [W - 2.5, 13, 2, 14]].forEach(([y, z, rate, out]) => {
        g.spread = [0, out, 0]; g.anim = { type: "spin", axis: [y, z], rate };
        dr.box(g, 2, y - 0.8, z - 0.8, 8, 1.6, 1.6, COL.alu);
        dr.box(g, 10, y - 1.6, z - 0.2, L - 20, 3.2, 2, COL.iron);
        dr.box(g, L - 10, y - 0.8, z - 0.8, 8, 1.6, 1.6, COL.alu);
      });
      g.spread = null; g.anim = null;
    } });

    // Two water-cooled charge-air coolers feeding the two intake plenums, on top of the W16.
    if (w16 && cfg.turbo !== "aucune") parts.push({ id: 11, dz: 88, call: { side: "r", at: [L - 8, W / 2, 47] }, draw: g => {
      dr.box(g, 5, W / 2 - 5, 41, L / 2 - 6.5, 10, 6, COL.alu);
      dr.box(g, L / 2 + 1.5, W / 2 - 5, 41, L / 2 - 6.5, 10, 6, COL.alu);
      dr.box(g, 9, W / 2 - 3.5, 47, L / 2 - 14.5, 7, 1.2, COL.red);
      dr.box(g, L / 2 + 5.5, W / 2 - 3.5, 47, L / 2 - 14.5, 7, 1.2, COL.red);
    } });

    const quad = cfg.turbo === "quad" || cfg.turbo === "quadseq";
    const perSide = quad ? [0.26, 0.74] : [0.5];                        // turbos along each side of a V engine
    const nT = quad ? 4 : cfg.turbo === "biseq" || cfg.turbo === "bi" ? 2 : ["simple", "vnt", "petit", "moyen"].includes(cfg.turbo) ? 1 : 0;
    parts.push({ id: 8, dy: 30, call: { side: "l", at: [nT ? L * (V && quad ? 0.26 : V && cfg.turbo === "bi" ? 0.5 : 0.3) : 8, W + (nT ? 8 : 2), nT ? 21 : 23] }, draw: g => {
      dr.box(g, 6, W, 20, L - 12, 3, 5, COL.dark);
      if (V && (cfg.turbo === "bi" || quad)) {                          // one or two turbos per bank, on the outside of the V
        perSide.forEach(k => dr.cyl(g, L * k, W + 8, 11, 4.2, 10, COL.iron, "#ffc400"));
        g.spread = [0, -60, 0];                                         // the far bank moves the other way when exploded
        dr.box(g, 6, -3, 20, L - 12, 3, 5, COL.dark);
        perSide.forEach(k => dr.cyl(g, L * k, -8, 11, 4.2, 10, COL.iron, "#ffc400"));
        g.spread = null;
      } else if (nT === 2) { dr.cyl(g, L * 0.3, W + 8, 11, 4.2, 10, COL.iron, "#ffc400"); dr.cyl(g, L * 0.7, W + 8, 11, 4.2, 10, COL.iron, "#ffc400"); }
      if (nT === 1) dr.cyl(g, L * 0.5, W + 9, 10.2, 5.8, 11, COL.iron, "#ffc400");   // just above the muffler
    } });

    parts.push({ id: 1, dz: 54, call: { side: "r", at: [L - 10, W / 2, 40] }, draw: g => {
      if (cfg.vtec) g.anim = { type: "vtec" };                          // lights up while VTEC is engaged (3D view)
      banks.forEach(([y, w]) => dr.box(g, 2, y + 2, 36, L - 4, w - 4, 4, cfg.vtec ? COL.black : COL.red));
      g.anim = null;
    } });

    parts.push({ id: 2, dz: 70, call: { side: "l", at: [6, rows[0], 43.5] }, draw: g => {
      rows.forEach((y, r) => {
        for (let i = 0; i < perRow; i++) {
          g.anim = { type: "spark", cyl: num(r, i) };     // lights up when its cylinder fires
          dr.box(g, 4 + i * step + shift(r), y - 2, 40, 4, 4, 3.5, COL.black);
        }
        g.anim = null;
      });
    } });

    return parts;
  }

  // Names of each numbered part for a configuration (used by the page's legend).
  function basePartNames(cfg, lang) {
    const n = count(cfg.cyl), vee = isV(cfg.cyl), nT = cfg.turbo === "biseq" ? 2 : ["simple", "vnt", "petit", "moyen"].includes(cfg.turbo) ? 1 : 0;
    if (lang === "en") return {
      1: vee ? "Valve covers ×2" : "Valve cover",
      2: `Ignition coils ×${n}`,
      3: cfg.ohv ? `Cylinder heads${vee ? " ×2" : ""}, ${n * 2} valves${vee ? ", and intake" : ""}` : vee ? "Cylinder heads ×2 and intake" : `Cylinder head, ${n * 4} valves`,
      4: `Pistons and connecting rods ×${n}`,
      5: vee ? "V engine block" : "Engine block",
      6: `Crankshaft, ${vee ? n / 2 + 1 : n + 1} main bearings`,
      7: "Oil pan",
      8: nT === 2 ? "Manifold and 2 turbos" : nT === 1 ? "Manifold and 1 turbo" : "Exhaust manifold",
      9: cfg.ohv ? "Timing chain and cam-in-block (pushrods)" : "Timing belt",
      10: cfg.exhaust === "droit" ? "Straight-pipe exhaust" : cfg.exhaust === "sport" ? "Sport exhaust" : "Exhaust and muffler",
    };
    return {
      1: vee ? "Couvre-culasses ×2" : "Couvre-culasse",
      2: `Bobines d'allumage ×${n}`,
      3: cfg.ohv ? `Culasse${vee ? "s ×2" : ""}, ${n * 2} soupapes${vee ? ", et admission" : ""}` : vee ? "Culasses ×2 et admission" : `Culasse ${n * 4} soupapes`,
      4: `Pistons et bielles ×${n}`,
      5: vee ? "Bloc moteur en V" : "Bloc moteur",
      6: `Vilebrequin, ${vee ? n / 2 + 1 : n + 1} paliers`,
      7: "Carter d'huile",
      8: nT === 2 ? "Collecteur et 2 turbos" : nT === 1 ? "Collecteur et 1 turbo" : "Collecteur d'échappement",
      9: cfg.ohv ? "Distribution par chaîne, arbre à cames central (culbuteurs)" : "Distribution par courroie",
      10: cfg.exhaust === "droit" ? "Échappement droit" : cfg.exhaust === "sport" ? "Échappement sport" : "Échappement et silencieux",
    };
  }

  function partNames(cfg, lang) {
    const names = basePartNames(cfg, lang);
    if (cfg.turbo === "compresseur") names[11] = lang === "en" ? "Supercharger (belt-driven)" : "Compresseur volumétrique (entraîné par courroie)";
    if (cfg.turbo === "bi") names[8] = lang === "en" ? "Manifold and 2 parallel turbos" : "Collecteur et 2 turbos en parallèle";
    if (cfg.turbo === "quad" || cfg.turbo === "quadseq") names[8] = lang === "en" ? "Manifolds and 4 turbos" : "Collecteurs et 4 turbos";
    if (cfg.cyl === "w16") {
      names[5] = lang === "en" ? "W engine block" : "Bloc moteur en W";
      names[6] = lang === "en" ? "Crankshaft, 8 crankpins" : "Vilebrequin, 8 manetons";
      if (cfg.turbo !== "aucune") names[11] = lang === "en" ? "Intake and 2 charge-air coolers" : "Admission et 2 refroidisseurs d'air";
    }
    if (cfg.vtec) {
      names[3] = lang === "en" ? `Cylinder head, ${(cfg.cyl || 4) * 4} valves, VTEC` : `Culasse ${(cfg.cyl || 4) * 4} soupapes, VTEC`;
      names[9] = lang === "en" ? "Timing belt, VTEC camshafts" : "Distribution par courroie, arbres à cames VTEC";
    }
    if (cfg.balance && cfg.cyl === 4) names[13] = lang === "en" ? "Balance shafts ×2" : "Arbres d'équilibrage ×2";
    if (cfg.itb) names[12] = lang === "en" ? `Individual throttle bodies ×${cfg.cyl || 6}` : `Papillons d'admission individuels ×${cfg.cyl || 6}`;
    return names;
  }

  function renderEngine(svgHost, opts) {
    const s = (opts && opts.scale) || 7;
    const P = makeProjector(s);
    const drawer = { box: (g, ...a) => box(P, g, ...a), cyl: (g, ...a) => cyl(P, s, g, ...a) };
    const model = { parts: buildEngine(drawer, (opts && opts.cfg) || { cyl: 6, turbo: "biseq", exhaust: "origine" }) };
    const svg = el("svg", { xmlns: NS, role: "img", "aria-label": (opts && opts.label) || "Engine" });
    svgHost.appendChild(svg);
    const root = el("g", {}, svg);
    const partGroups = [];

    for (const part of model.parts) {
      const g = el("g", { class: part.inner ? "part inner" : "part", "data-id": part.id }, root);
      part.draw(g);
      const [ox, oy] = P(part.dx || 0, part.dy || 0, part.dz || 0);
      const [zx, zy] = P(0, 0, 0);
      partGroups.push({ g, part, off: [ox - zx, oy - zy] });
    }

    // Callouts (shown when exploded).
    const calls = el("g", { class: "callouts" }, svg);
    let minX = Infinity, maxX = -Infinity;
    const anchors = [];
    for (const pg of partGroups) {
      const c = pg.part.call;
      if (!c) continue;
      let [ax, ay] = P(...c.at);
      ax += pg.off[0]; ay += pg.off[1];
      anchors.push({ id: pg.part.id, side: c.side, ax, ay });
      minX = Math.min(minX, ax); maxX = Math.max(maxX, ax);
    }

    const setMode = exploded => {
      svg.classList.toggle("exploded", exploded);
      svg.classList.toggle("assembled", !exploded);
      for (const pg of partGroups) {
        pg.g.style.transform = exploded ? `translate(${pg.off[0]}px, ${pg.off[1]}px)` : "translate(0,0)";
      }
    };

    // Fit viewBox to the exploded state + callout columns.
    let bx0 = Infinity, by0 = Infinity, bx1 = -Infinity, by1 = -Infinity;
    for (const pg of partGroups) {
      const b = pg.g.getBBox();
      for (const [dx, dy] of [[0, 0], pg.off]) {
        bx0 = Math.min(bx0, b.x + dx); by0 = Math.min(by0, b.y + dy);
        bx1 = Math.max(bx1, b.x + b.width + dx); by1 = Math.max(by1, b.y + b.height + dy);
      }
    }
    const bb = { x: bx0, y: by0, width: bx1 - bx0, height: by1 - by0 };
    let lx = bb.x - 40, rx = bb.x + bb.width + 40;
    // Labels sit in a column on each side; push them apart so none overlap.
    for (const side of ["l", "r"]) {
      let last = -Infinity;
      anchors.filter(a => a.side === side).sort((p, q) => p.ay - q.ay).forEach(a => {
        a.ly = Math.max(a.ay, last + 42); last = a.ly;
      });
    }
    for (const a of anchors) {
      const tx = a.side === "r" ? rx : lx;
      const ex = a.side === "r" ? tx - 24 : tx + 24; // elbow before the label
      el("polyline", { points: `${a.ax},${a.ay} ${ex},${a.ay} ${tx},${a.ly}`, fill: "none", stroke: INK, "stroke-width": 1.2 }, calls);
      el("circle", { cx: a.ax, cy: a.ay, r: 3, fill: INK }, calls);
      const cx = a.side === "r" ? tx + 18 : tx - 18;
      el("rect", { x: cx - 17, y: a.ly - 17, width: 34, height: 34, fill: "#e4e6e9", stroke: INK, "stroke-width": 1.6, "data-call": a.id }, calls);
      const t = el("text", { x: cx, y: a.ly + 7, "text-anchor": "middle", "font-family": "IBM Plex Mono, monospace", "font-size": 19, "font-weight": 500, fill: INK }, calls);
      t.textContent = a.id;
    }
    const pad = 20;
    if (opts && opts.fit === "assembled") {
      // Frame only the assembled engine (used where it never explodes).
      const a = root.getBBox();
      svg.setAttribute("viewBox", `${(a.x - pad).toFixed(0)} ${(a.y - pad).toFixed(0)} ${(a.width + pad * 2).toFixed(0)} ${(a.height + pad * 2).toFixed(0)}`);
    } else {
      const vx = lx - 30 - pad, vw = (rx + 30 + pad) - vx;
      const bottom = Math.max(bb.y + bb.height, ...anchors.map(a => a.ly + 20));
      const top = Math.min(bb.y, ...anchors.map(a => a.ly - 20));
      svg.setAttribute("viewBox", `${vx.toFixed(0)} ${(top - pad).toFixed(0)} ${vw.toFixed(0)} ${(bottom - top + pad * 2).toFixed(0)}`);
    }

    setMode(!!(opts && opts.exploded));
    return { svg, setMode, highlight: id => {
      calls.querySelectorAll("rect").forEach(r => r.setAttribute("fill", r.dataset.call == id ? "#ffc400" : "#e4e6e9"));
    } };
  }

  window.FiringOrderIso = { renderEngine, partNames, buildEngine, COL, INK };
})();
