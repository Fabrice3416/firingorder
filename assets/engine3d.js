// Firing Order — real 3D view of the engine (Canvas 2D, no libraries).
// Uses the same model as the flat drawing (FiringOrderIso.buildEngine), turned into polygons,
// rotated freely, flat-shaded with the site's palette, and drawn back to front.
(function () {
  const { buildEngine, COL, INK } = window.FiringOrderIso;
  const SEG = 20;                                   // sides of a cylinder
  const RING = ["#ffc400", "#e3ad00", "#b88a00"];
  const DEG = Math.PI / 180;
  const ISO_YAW = 45 * DEG, ISO_PITCH = 35.26 * DEG; // same angle as the flat drawing
  const LIGHT = norm([-0.4, 0.8, 0.45]);            // in view space: from the upper left, toward the viewer
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

  function norm(v) { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const avg = pts => pts.reduce((s, p) => [s[0] + p[0] / pts.length, s[1] + p[1] / pts.length, s[2] + p[2] / pts.length], [0, 0, 0]);

  // A face with its outward normal (oriented away from the shape's centre).
  function face(pts, col, centre, opts) {
    let n = norm(cross(sub(pts[1], pts[0]), sub(pts[2], pts[0])));
    if (dot(n, sub(avg(pts), centre)) < 0) n = n.map(x => -x);
    return Object.assign({ pts, col, n }, opts);
  }
  // Push faces, tagging them with the shape's own explode shift (out.spread), if the model set one.
  const put = (out, f) => { f.spread = out.spread || [0, 0, 0]; f.anim = out.anim || null; f.shape = out.shapeNo || 0; out.push(f); return f; };
  const newShape = out => { out.shapeNo = (out.shapeNo || 0) + 1; }; // each box, cylinder or prism is one convex solid

  // ---- Running engine: move the tagged parts for a given crank angle ----
  // m = { angle (degrees, 0–720 for a 4-stroke cycle), phases: { cylinder or rotor number: firing angle }, period }
  const FLASH = ["#ffc400", "#e3ad00", "#b88a00"];
  const rotYZ = (p, c, a) => { const ca = Math.cos(a), sa = Math.sin(a), y = p[1] - c[0], z = p[2] - c[1];
    return [p[0], c[0] + y * ca - z * sa, c[1] + y * sa + z * ca]; };
  const rotN = (n, a) => { const ca = Math.cos(a), sa = Math.sin(a); return [n[0], n[1] * ca - n[2] * sa, n[1] * sa + n[2] * ca]; };
  const since = (m, c) => (((m.angle - (m.phases[c] || 0)) % m.period) + m.period) % m.period; // degrees since this one fired
  function animate(f, m) {
    const a = f.anim;
    if (a.type === "piston") {
      const dz = 3.5 * (Math.cos((m.angle - (m.phases[a.cyl] || 0)) * DEG) - 1);   // top dead centre when it fires
      const hot = since(m, a.cyl) < 50 && f.n[2] > 0.9;                           // flash on the crown
      return { pts: f.pts.map(p => [p[0], p[1], p[2] + dz]), n: f.n, col: hot ? FLASH : f.col };
    }
    if (a.type === "pistonY") {                                                   // boxer: pistons move sideways
      const dy = a.dir * 3.5 * (Math.cos((m.angle - (m.phases[a.cyl] || 0)) * DEG) - 1);
      const hot = since(m, a.cyl) < 50 && f.n[1] * a.dir > 0.9;
      return { pts: f.pts.map(p => [p[0], p[1] + dy, p[2]]), n: f.n, col: hot ? FLASH : f.col };
    }
    if (a.type === "spin") {
      const t = m.angle * DEG * (a.rate || 1);                                  // rate: turns per crank turn (balance shafts: 2 and -2)
      return { pts: f.pts.map(p => rotYZ(p, a.axis, t)), n: rotN(f.n, t), col: f.col };
    }
    if (a.type === "vtec") return { pts: f.pts, n: f.n, col: m.vtec ? FLASH : f.col };
    if (a.type === "spark") return { pts: f.pts, n: f.n, col: since(m, a.cyl) < 55 ? FLASH : f.col };
    if (a.type === "rotor" || a.type === "lobe") {
      const al = (m.angle - (m.phases[a.cyl] || 0)) * DEG;                         // eccentric shaft angle for this rotor
      const off = [a.e * Math.sin(al), a.e * Math.cos(al)];
      if (a.type === "lobe") {
        const d = [a.centre[0] + off[0] - a.home[0], a.centre[1] + off[1] - a.home[1]];
        return { pts: f.pts.map(p => [p[0], p[1] + d[0], p[2] + d[1]]), n: f.n, col: f.col };
      }
      const turn = -al / 3;                                                          // the rotor turns at a third of the shaft speed
      return { pts: f.pts.map(p => { const q = rotYZ(p, a.centre, turn); return [q[0], q[1] + off[0], q[2] + off[1]]; }),
        n: rotN(f.n, turn), col: since(m, a.cyl) < 50 && Math.abs(f.n[0]) > 0.9 ? FLASH : f.col };
    }
    return { pts: f.pts, n: f.n, col: f.col };
  }

  // Turn an engine model into polygon faces, part by part.
  // model(drawer, cfg) returns parts; default is the piston engine of FiringOrderIso.
  function collect(cfg, model) {
    const drawer = {
      box(out, x, y, z, w, d, h, c) {
        newShape(out);
        const v = [[x, y, z], [x + w, y, z], [x + w, y + d, z], [x, y + d, z], [x, y, z + h], [x + w, y, z + h], [x + w, y + d, z + h], [x, y + d, z + h]];
        const ctr = [x + w / 2, y + d / 2, z + h / 2];
        [[4, 5, 6, 7], [0, 1, 2, 3], [0, 1, 5, 4], [3, 2, 6, 7], [1, 2, 6, 5], [0, 3, 7, 4]]
          .forEach(f => put(out, face(f.map(i => v[i]), c, ctr)));
      },
      cyl(out, cx, cy, z, r, h, c, ring) {
        newShape(out);
        const ctr = [cx, cy, z + h / 2], bot = [], top = [];
        for (let i = 0; i < SEG; i++) {
          const a = i / SEG * 2 * Math.PI;
          bot.push([cx + r * Math.cos(a), cy + r * Math.sin(a), z]);
          top.push([cx + r * Math.cos(a), cy + r * Math.sin(a), z + h]);
        }
        for (let i = 0; i < SEG; i++) {
          const j = (i + 1) % SEG;
          put(out, face([bot[i], bot[j], top[j], top[i]], c, ctr, { soft: true }));
        }
        put(out, face(top, c, ctr)); put(out, face(bot, c, ctr));
        if (ring) {
          const rr = [];
          for (let i = 0; i < SEG; i++) { const a = i / SEG * 2 * Math.PI; rr.push([cx + r * 0.55 * Math.cos(a), cy + r * 0.55 * Math.sin(a), z + h + 0.05]); }
          put(out, Object.assign(face(rr, RING, ctr), { n: [0, 0, 1] }));
        }
      },
      // Outline in the (y, z) plane, extruded along x from x0 over len (housings, rotors).
      prismX(out, outline, x0, len, c) {
        newShape(out);
        const a = outline.map(([y, z]) => [x0, y, z]), b = outline.map(([y, z]) => [x0 + len, y, z]);
        const cy = outline.reduce((s, p) => s + p[0], 0) / outline.length, cz = outline.reduce((s, p) => s + p[1], 0) / outline.length;
        const ctr = [x0 + len / 2, cy, cz];
        for (let i = 0; i < outline.length; i++) {
          const j = (i + 1) % outline.length;
          put(out, face([a[i], a[j], b[j], b[i]], c, ctr, { soft: true }));
        }
        put(out, Object.assign(face(a, c, ctr), { n: [-1, 0, 0] }));
        put(out, Object.assign(face(b, c, ctr), { n: [1, 0, 0] }));
      },
      // Outline in the (x, z) plane, extruded along y (boxer cylinders and pistons lie across the engine).
      prismY(out, outline, y0, len, c) {
        newShape(out);
        const a = outline.map(([x, z]) => [x, y0, z]), b = outline.map(([x, z]) => [x, y0 + len, z]);
        const cx = outline.reduce((s, p) => s + p[0], 0) / outline.length, cz = outline.reduce((s, p) => s + p[1], 0) / outline.length;
        const ctr = [cx, y0 + len / 2, cz];
        for (let i = 0; i < outline.length; i++) {
          const j = (i + 1) % outline.length;
          put(out, face([a[i], a[j], b[j], b[i]], c, ctr, { soft: true }));
        }
        put(out, Object.assign(face(a, c, ctr), { n: [0, -1, 0] }));
        put(out, Object.assign(face(b, c, ctr), { n: [0, 1, 0] }));
      },
      cylY(out, cx, cz, y0, len, r, c) {
        const ring = [];
        for (let i = 0; i < SEG; i++) { const a = i / SEG * 2 * Math.PI; ring.push([cx + r * Math.cos(a), cz + r * Math.sin(a)]); }
        drawer.prismY(out, ring, y0, len, c);
      },
      // Cylinder lying along x (shafts, pulleys).
      cylX(out, cy, cz, x0, len, r, c) {
        const ring = [];
        for (let i = 0; i < SEG; i++) { const a = i / SEG * 2 * Math.PI; ring.push([cy + r * Math.cos(a), cz + r * Math.sin(a)]); }
        drawer.prismX(out, ring, x0, len, c);
      },
    };
    return (model || buildEngine)(drawer, cfg).map(p => {
      const faces = []; p.draw(faces);
      return { id: p.id, faces, off: [p.dx || 0, p.dy || 0, p.dz || 0], inner: !!p.inner, call: p.call };
    });
  }

  // ---- 2D helpers for draw ordering (screen plane of the view space) ----
  const cross2 = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  function hull(pts) {                                   // convex hull, counter-clockwise
    const p = pts.map(q => [q[0], q[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (p.length < 3) return p;
    const lo = [], up = [];
    for (const q of p) { while (lo.length > 1 && cross2(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (let i = p.length - 1; i >= 0; i--) { const q = p[i]; while (up.length > 1 && cross2(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
    return lo.slice(0, -1).concat(up.slice(0, -1));
  }
  function clip(subject, by) {                           // part of a convex polygon inside another (both CCW)
    let out = subject;
    for (let i = 0; i < by.length && out.length; i++) {
      const a = by[i], b = by[(i + 1) % by.length], inp = out; out = [];
      for (let k = 0; k < inp.length; k++) {
        const p = inp[k], q = inp[(k + 1) % inp.length], dp = cross2(a, b, p), dq = cross2(a, b, q);
        if (dp >= 0) out.push(p);
        if ((dp >= 0) !== (dq >= 0)) { const t = dp / (dp - dq); out.push([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]); }
      }
    }
    return out;
  }
  const area = P => Math.abs(P.reduce((s, q, i) => s + cross2([0, 0], q, P[(i + 1) % P.length]), 0)) / 2;
  function inside(poly, x, y) {
    let c = false;
    for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      const [xi, yi] = poly[i], [xj, yj] = poly[j];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
    }
    return c;
  }
  // How near a solid's front surface is at a screen point (z of its visible face there).
  function depthAt(S, c, strict) {
    let z = -Infinity;
    for (const f of S.vf) if (inside(f.pts, c[0], c[1])) {
      const o = f.pts[0], n = f.n;
      z = Math.max(z, o[2] - (n[0] * (c[0] - o[0]) + n[1] * (c[1] - o[1])) / n[2]);
    }
    return z === -Infinity ? (strict ? null : S.depth) : z;
  }

  function create(canvas, opts) {
    const ctx = canvas.getContext("2d");
    const state = {
      yaw: ISO_YAW, pitch: ISO_PITCH, t: opts.exploded ? 1 : 0, target: opts.exploded ? 1 : 0,
      highlight: null, hover: null, auto: !reduced, dirty: true, w: 0, h: 0, dpr: 1, motion: null,
    };
    let parts = [], frames = null, centre = [0, 0, 0], radius = 1, drawn = [], raf = 0, anim = null;

    function setConfig(cfg) {
      parts = collect(cfg, opts.model);
      // Frame the model for any rotation: centre and radius, assembled and exploded.
      // The view blends between the two as the parts spread out.
      const frameOf = k => {
        const pts = [];
        parts.forEach(p => p.faces.forEach(f => f.pts.forEach(q => pts.push([0, 1, 2].map(i => q[i] + (p.off[i] + f.spread[i]) * k)))));
        const lo = [0, 1, 2].map(i => Math.min(...pts.map(q => q[i]))), hi = [0, 1, 2].map(i => Math.max(...pts.map(q => q[i])));
        const c = lo.map((v, i) => (v + hi[i]) / 2);
        return { c, r: Math.max(...pts.map(q => Math.hypot(q[0] - c[0], q[1] - c[1], q[2] - c[2]))) };
      };
      frames = [frameOf(0), frameOf(1)];
      request();
    }

    function resize() {
      const r = canvas.getBoundingClientRect();
      state.dpr = Math.min(2, window.devicePixelRatio || 1);
      state.w = r.width; state.h = r.height;
      canvas.width = Math.round(r.width * state.dpr); canvas.height = Math.round(r.height * state.dpr);
      request();
    }

    // World → view: rotate around the vertical axis (yaw), then tilt (pitch).
    function view(p) {
      const cy = Math.cos(state.yaw), sy = Math.sin(state.yaw), cp = Math.cos(state.pitch), sp = Math.sin(state.pitch);
      const x1 = p[0] * cy - p[1] * sy, y1 = p[0] * sy + p[1] * cy, z1 = p[2];
      return [x1, -y1 * sp + z1 * cp, y1 * cp + z1 * sp]; // [right, up, toward the viewer]
    }
    function viewDir(n) {
      const cy = Math.cos(state.yaw), sy = Math.sin(state.yaw), cp = Math.cos(state.pitch), sp = Math.sin(state.pitch);
      const x1 = n[0] * cy - n[1] * sy, y1 = n[0] * sy + n[1] * cy, z1 = n[2];
      return [x1, -y1 * sp + z1 * cp, y1 * cp + z1 * sp]; // [right, up, toward viewer]
    }

    function draw() {
      raf = 0;
      const { w, h, dpr } = state;
      if (!w || !h || !frames) return;
      const e0 = ease(state.t), [fa, fe] = frames;
      centre = fa.c.map((v, i) => v + (fe.c[i] - v) * e0);
      radius = fa.r + (fe.r - fa.r) * e0;
      const narrow = w < 520;                              // phones: no numbered labels, the model gets the room
      const margin = narrow ? 8 : 20 + 50 * e0;
      const scale = Math.max(1, Math.min((w - 2 * margin) / (2 * radius), (h - 20) / (2 * radius)));
      const ox = w / 2, oy = h / 2;
      const toScreen = v => [ox + v[0] * scale, oy - v[1] * scale];
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);

      // Group faces by solid. Each solid is convex, so its visible faces never overlap each other;
      // only the order between solids matters.
      const e = ease(state.t), shapes = new Map();
      for (const p of parts) {
        if (p.inner && e < 0.35) continue; // pistons and crank are hidden inside the block when assembled
        for (const f of p.faces) {
          const A = state.motion && f.anim ? animate(f, state.motion) : f;
          const o = [0, 1, 2].map(k => (p.off[k] + f.spread[k]) * e);
          const world = A.pts.map(q => [q[0] + o[0] - centre[0], q[1] + o[1] - centre[1], q[2] + o[2] - centre[2]]);
          const key = p.id + ":" + f.shape;
          let S = shapes.get(key);
          if (!S) { S = { id: p.id, faces: [], vf: [] }; shapes.set(key, S); }
          const nv = viewDir(A.n);
          if (nv[2] <= 0.0001) continue; // facing away
          const vp = world.map(view), b = dot(nv, LIGHT);
          S.vf.push({ pts: vp, n: nv });
          S.faces.push({ id: p.id, pts: vp.map(toScreen), col: A.col[b > 0.55 ? 0 : b > 0.12 ? 1 : 2], soft: f.soft });
        }
      }
      const list = orderShapes([...shapes.values()].filter(S => S.vf.length)).flatMap(S => S.faces);

      drawn = [];
      const focus = state.highlight ?? state.hover;
      for (const f of list) {
        const path = new Path2D();
        f.pts.forEach((q, i) => i ? path.lineTo(q[0], q[1]) : path.moveTo(q[0], q[1]));
        path.closePath();
        ctx.globalAlpha = focus != null && f.id !== focus ? 0.18 : 1;
        ctx.fillStyle = f.col; ctx.fill(path);
        ctx.lineJoin = "round";
        if (f.soft) { ctx.strokeStyle = f.col; ctx.lineWidth = 0.8; }
        else { ctx.strokeStyle = INK; ctx.lineWidth = 1.3; }
        ctx.stroke(path);
        drawn.push({ id: f.id, path });
      }
      ctx.globalAlpha = 1;
      if (state.t > 0.92 && !narrow) drawCallouts(scale, toScreen, focus);
    }

    // Numbered labels in two columns, joined to their part by a leader line.
    function drawCallouts(scale, toScreen, focus) {
      const items = parts.map(p => {
        const a = p.call.at, sh = p.call.spread || [0, 0, 0];
        const q = toScreen(view([0, 1, 2].map(i => a[i] + p.off[i] + sh[i] - centre[i])));
        return { id: p.id, ax: q[0], ay: q[1] };
      });
      const mid = state.w / 2;
      for (const side of ["l", "r"]) {
        const col = items.filter(i => (side === "l") === (i.ax < mid)).sort((a, b) => a.ay - b.ay);
        let last = -Infinity;
        col.forEach(i => { i.side = side; i.ly = Math.max(i.ay, last + 34); last = i.ly; });
        const over = last + 20 - state.h; if (over > 0) col.forEach(i => i.ly -= over);
      }
      ctx.font = "500 15px 'IBM Plex Mono', monospace"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
      for (const i of items) {
        const x = i.side === "l" ? 26 : state.w - 26, ex = i.side === "l" ? 50 : state.w - 50;
        ctx.globalAlpha = focus != null && i.id !== focus ? 0.3 : 1;
        ctx.strokeStyle = INK; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(i.ax, i.ay); ctx.lineTo(ex, i.ly); ctx.lineTo(x, i.ly); ctx.stroke();
        ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(i.ax, i.ay, 2.5, 0, 2 * Math.PI); ctx.fill();
        ctx.fillStyle = i.id === focus ? "#ffc400" : "#e4e6e9";
        ctx.fillRect(x - 14, i.ly - 14, 28, 28); ctx.lineWidth = 1.6; ctx.strokeRect(x - 14, i.ly - 14, 28, 28);
        ctx.fillStyle = INK; ctx.fillText(String(i.id), x, i.ly + 1);
      }
      ctx.globalAlpha = 1;
    }

    // Order solids back to front (view space: x right, y up, z toward the viewer).
    // Two solids only need an order where they cover the same spot on screen: take a point in the
    // overlap of their outlines and compare how near each one is there. Each solid is convex, so
    // that one point settles the order for the whole overlap.
    function orderShapes(list) {
      const n = list.length;
      list.forEach(S => {
        const pts = S.vf.flatMap(f => f.pts);
        S.hull = hull(pts); S.after = []; S.need = 0; S.needW = 0;
        S.box = [Math.min(...pts.map(q => q[0])), Math.min(...pts.map(q => q[1])), Math.max(...pts.map(q => q[0])), Math.max(...pts.map(q => q[1]))];
        S.depth = pts.reduce((d, q) => d + q[2], 0) / pts.length;
      });
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        const A = list[i], B = list[j], a = A.box, b = B.box;
        if (a[2] <= b[0] || b[2] <= a[0] || a[3] <= b[1] || b[3] <= a[1]) continue;
        const P = clip(A.hull, B.hull);
        const w = P.length < 3 ? 0 : area(P);
        if (w < 1e-3) continue;
        // Compare at the centre of the overlap; if a face edge makes that point ambiguous, try points
        // part-way towards the overlap's corners.
        const c = [P.reduce((s, q) => s + q[0], 0) / P.length, P.reduce((s, q) => s + q[1], 0) / P.length];
        const probes = [c, ...P.map(q => [c[0] + (q[0] - c[0]) * 0.6, c[1] + (q[1] - c[1]) * 0.6])];
        let za = null, zb = null;
        for (const q of probes) { za = depthAt(A, q, true); zb = depthAt(B, q, true); if (za != null && zb != null) break; }
        if (za == null || zb == null) { za = depthAt(A, c); zb = depthAt(B, c); }
        if (za < zb) { A.after.push([B, w]); B.need++; B.needW += w; }       // A is farther: draw it first
        else if (zb < za) { B.after.push([A, w]); A.need++; A.needW += w; }
      }
      // Topological sort, farthest first among the solids that are free to go. When solids overlap
      // in a loop (A over B over C over A), no order is right everywhere: release the solid whose
      // pending overlaps are the smallest, so the error covers as few pixels as possible.
      const out = [], left = new Set(list);
      while (left.size) {
        let pick = null;
        for (const S of left) if (S.need === 0 && (!pick || S.depth < pick.depth)) pick = S;
        if (!pick) for (const S of left) if (!pick || S.needW < pick.needW || (S.needW === pick.needW && S.depth < pick.depth)) pick = S;
        left.delete(pick); out.push(pick);
        for (const [T, w] of pick.after) { T.need--; T.needW -= w; }
      }
      return out;
    }

    const ease = t => t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    function request() { if (!raf) raf = requestAnimationFrame(tick); }
    function tick(now) {
      raf = 0;
      let again = false;
      if (anim) {
        // The explode is triggered by the visitor and shows what moves: keep it, a bit shorter if motion is reduced.
        const k = Math.max(0, Math.min(1, (now - anim.start) / (reduced ? 550 : 900)));
        state.t = anim.from + (anim.to - anim.from) * k;
        if (k < 1) again = true; else anim = null;
      }
      if (state.auto && !dragging) { state.yaw += 0.0025; again = true; }
      draw();
      if (again) request();
    }

    function setExploded(on) {
      state.target = on ? 1 : 0;
      anim = { from: state.t, to: state.target, start: performance.now() };
      request();
    }
    function highlight(id) { state.highlight = id == null ? null : Number(id); request(); }
    // Engine running: parts move for this crank angle. null puts everything back at rest.
    function setMotion(m) { state.motion = m; if (m) state.auto = false; request(); }
    function resetView() { state.yaw = ISO_YAW; state.pitch = ISO_PITCH; request(); }
    const stopAuto = () => { state.auto = false; };

    function pick(x, y) {
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (let i = drawn.length - 1; i >= 0; i--) if (ctx.isPointInPath(drawn[i].path, x, y)) return drawn[i].id;
      return null;
    }

    // Pointer: drag to rotate, click a part to isolate it, hover to preview.
    let dragging = false, sx = 0, sy = 0, moved = 0;
    canvas.addEventListener("pointerdown", e => {
      dragging = true; moved = 0; sx = e.clientX; sy = e.clientY; stopAuto();
      canvas.setPointerCapture(e.pointerId);
    });
    canvas.addEventListener("pointermove", e => {
      const r = canvas.getBoundingClientRect();
      if (dragging) {
        const dx = e.clientX - sx, dy = e.clientY - sy; sx = e.clientX; sy = e.clientY; moved += Math.abs(dx) + Math.abs(dy);
        state.yaw -= dx * 0.009;
        state.pitch = Math.max(2 * DEG, Math.min(88 * DEG, state.pitch + dy * 0.007));
        request();
      } else if (e.pointerType === "mouse") {
        const id = pick(e.clientX - r.left, e.clientY - r.top);
        if (id !== state.hover) { state.hover = id; canvas.style.cursor = id != null ? "pointer" : ""; request(); opts.onHover && opts.onHover(id); }
      }
    });
    const end = e => {
      if (!dragging) return;
      dragging = false;
      if (moved < 5) {
        const r = canvas.getBoundingClientRect();
        const id = pick(e.clientX - r.left, e.clientY - r.top);
        highlight(id === state.highlight ? null : id);
        opts.onSelect && opts.onSelect(state.highlight);
      }
    };
    canvas.addEventListener("pointerup", end);
    canvas.addEventListener("pointercancel", () => { dragging = false; });
    canvas.addEventListener("pointerleave", () => { if (state.hover != null) { state.hover = null; request(); opts.onHover && opts.onHover(null); } });

    // Keyboard: arrows rotate, 0 resets, Escape clears the selection.
    canvas.addEventListener("keydown", e => {
      const k = e.key;
      if (k === "ArrowLeft") state.yaw += 10 * DEG;
      else if (k === "ArrowRight") state.yaw -= 10 * DEG;
      else if (k === "ArrowUp") state.pitch = Math.min(88 * DEG, state.pitch + 8 * DEG);
      else if (k === "ArrowDown") state.pitch = Math.max(2 * DEG, state.pitch - 8 * DEG);
      else if (k === "0" || k === "Home") resetView();
      else if (k === "Escape") { highlight(null); opts.onSelect && opts.onSelect(null); }
      else return;
      e.preventDefault(); stopAuto(); request();
    });

    new ResizeObserver(resize).observe(canvas);
    resize();
    setConfig(opts.cfg);
    return { setConfig, setExploded, highlight, resetView, stopAuto, setMotion };
  }

  window.FiringOrder3D = { create, supported: !!document.createElement("canvas").getContext && typeof Path2D === "function" };
})();
