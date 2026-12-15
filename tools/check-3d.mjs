// 3D checks, without a browser:  node tools/check-3d.mjs [engine ...]
// 1. draw order: for sample screen points, is the solid really in front the one painted last?
// 2. exploded view: do boxes of two different parts still overlap in space?
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
const A = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "assets") + "/";
const window = { matchMedia: () => ({ matches: false }), devicePixelRatio: 1 };
const document = { createElement: () => ({ getContext: 1 }) };
const load = s => new Function("window", "document", "matchMedia", "Path2D", "ResizeObserver", "performance", "requestAnimationFrame", s)(
  window, document, window.matchMedia, function () {}, function () { return { observe() {} }; }, { now: () => 0 }, () => 1);
["iso.js", "model-rotary.js", "model-boxer.js"].forEach(f => load(fs.readFileSync(A + f, "utf8")));
load(fs.readFileSync(A + "engine3d.js", "utf8")
  .replace("window.FiringOrder3D = { create,", "window.FiringOrder3D = { dbg: { collect, animate }, create,")
  .replace("function orderShapes(list) {", "window.__order = orderShapes; function orderShapes(list) {"));
const B = window.FiringOrderBoxer.buildBoxer, R = window.FiringOrderRotary.buildRotary;
const CASES = {
  sr20: [{ cyl: 4, turbo: "moyen" }], "sr20-gtir": [{ cyl: 4, turbo: "moyen", itb: true }],
  coyote: [{ cyl: 8, turbo: "aucune" }], "coyote-sc": [{ cyl: 8, turbo: "compresseur" }], "coyote-flat": [{ cyl: "v8f", turbo: "compresseur", exhaust: "droit" }],
  beetle: [{ cyl: "b4a", turbo: "aucune" }, B], "beetle-t": [{ cyl: "b4a", turbo: "simple", exhaust: "sport" }, B],
  w16: [{ cyl: "w16", turbo: "quadseq" }], "w16-na": [{ cyl: "w16", turbo: "aucune", exhaust: "droit" }], "w16-bi": [{ cyl: "w16", turbo: "bi", exhaust: "sport" }], "v8-quad": [{ cyl: "v8f", turbo: "quad" }],
  "2jz": [{ cyl: 6, turbo: "biseq" }], rb26: [{ cyl: 6, turbo: "bi", itb: true }], ls3: [{ cyl: 8, turbo: "aucune", ohv: true }],
  "ls3-sc": [{ cyl: 8, turbo: "compresseur", ohv: true }], f136: [{ cyl: "v8f", turbo: "aucune" }], b18c: [{ cyl: 4, turbo: "aucune", vtec: true }],
  vr38: [{ cyl: "v6", turbo: "bi" }], "v6-na": [{ cyl: "v6", turbo: "aucune", exhaust: "sport" }], "v6-simple": [{ cyl: "v6", turbo: "simple", exhaust: "droit" }], "f136-bi": [{ cyl: "v8f", turbo: "bi" }],
  inline5: [{ cyl: 5, turbo: "moyen" }], "inline5-na": [{ cyl: 5, turbo: "aucune", exhaust: "droit" }],
  "4g63": [{ cyl: 4, turbo: "moyen", balance: true }], "4g63-big": [{ cyl: 4, turbo: "simple", balance: true, exhaust: "droit" }],
  s54: [{ cyl: 6, turbo: "aucune", itb: true }], "s54-turbo": [{ cyl: 6, turbo: "simple", itb: true, exhaust: "sport" }],
  inline3: [{ cyl: 3, turbo: "petit" }], "inline3-na": [{ cyl: 3, turbo: "aucune", exhaust: "sport" }],
  v10: [{ cyl: 10, turbo: "aucune", itb: true }], "v10-bi": [{ cyl: 10, turbo: "bi", exhaust: "droit" }],
  tdi: [{ cyl: "d4", turbo: "vnt" }], ej20: [{ cyl: "b4", turbo: "simple" }, B], flat6: [{ cyl: "b6", turbo: "aucune" }, B],
  "flat6-bi": [{ cyl: "b6", turbo: "bi", exhaust: "sport" }, B], "13b": [{ cyl: "r2", turbo: "biseq" }, R], "13b-r4": [{ cyl: "r4", turbo: "aucune" }, R], "20b": [{ cyl: "r3", turbo: "biseq" }, R],
};
const ctx = new Proxy({}, { get: () => () => {}, set: () => true });
const { dbg, create } = window.FiringOrder3D;
create({ getContext: () => ctx, getBoundingClientRect: () => ({ width: 0, height: 0 }), addEventListener() {} }, { cfg: CASES["2jz"][0], exploded: true });
const DEG = Math.PI / 180;
const inside = (P, X, Y) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, yi] = P[i], [xj, yj] = P[j]; if ((yi > Y) !== (yj > Y) && X < (xj - xi) * (Y - yi) / (yj - yi) + xi) c = !c; } return c; };
const zAt = (f, X, Y) => { const o = f.pts[0], n = f.n; return o[2] - (n[0] * (X - o[0]) + n[1] * (Y - o[1])) / n[2]; };

function order(parts, yaw, pitch, e, angle, errs) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  const view = p => { const y1 = p[0] * sy + p[1] * cy; return [p[0] * cy - p[1] * sy, -y1 * sp + p[2] * cp, y1 * cp + p[2] * sp]; };
  const shapes = new Map(), m = { angle, phases: { 1: 0, 2: 240, 3: 480, 4: 360, 5: 600, 6: 120, 7: 180, 8: 540, 9: 300, 10: 660 }, period: 720 };
  for (const p of parts) {
    if (p.inner && e < 0.35) continue;
    for (const f of p.faces) {
      const a = angle != null && f.anim ? dbg.animate(f, m) : f, k = p.id + ":" + f.shape;
      if (!shapes.has(k)) shapes.set(k, { key: k, vf: [] });
      const n = view(a.n);
      if (n[2] > 1e-4) shapes.get(k).vf.push({ n, pts: a.pts.map(q => view([0, 1, 2].map(i => q[i] + (p.off[i] + f.spread[i]) * e))) });
    }
  }
  const list = window.__order([...shapes.values()].filter(S => S.vf.length)), pts = list.flatMap(S => S.vf.flatMap(f => f.pts));
  const xs = pts.map(q => q[0]), ys = pts.map(q => q[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const N = 90; let bad = 0;
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const X = x0 + (x1 - x0) * (i + .5) / N, Y = y0 + (y1 - y0) * (j + .5) / N; let last = null, best = null, bz = -1e9;
    for (const S of list) { let z = null; for (const f of S.vf) if (inside(f.pts, X, Y)) z = Math.max(z ?? -1e9, zAt(f, X, Y)); if (z == null) continue; last = S; if (z > bz + 0.02) { bz = z; best = S; } }
    if (last !== best) { bad++; const k = `${best.key} over ${last.key}`; errs.set(k, (errs.get(k) || 0) + 1); }
  }
  return bad;
}
function overlaps(parts) {
  const S = [];
  for (const p of parts) { const m = new Map(); for (const f of p.faces) { let s = m.get(f.shape); if (!s) { s = { id: p.id, lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] }; m.set(f.shape, s); S.push(s); }
    for (const q of f.pts) for (let i = 0; i < 3; i++) { const v = q[i] + p.off[i] + f.spread[i]; s.lo[i] = Math.min(s.lo[i], v); s.hi[i] = Math.max(s.hi[i], v); } } }
  const out = new Set();
  S.forEach((a, i) => S.slice(i + 1).forEach(b => { if (a.id !== b.id && [0, 1, 2].every(k => Math.min(a.hi[k], b.hi[k]) - Math.max(a.lo[k], b.lo[k]) > 0.3)) out.add(`${a.id}x${b.id}`); }));
  return [...out].join(" ") || "none";
}
const want = process.argv.slice(2);
for (const [name, [cfg, model]] of Object.entries(CASES)) {
  if (want.length && !want.includes(name)) continue;
  const parts = dbg.collect(Object.assign({ exhaust: "origine" }, cfg), model), res = [];
  for (const e of [1, 0]) { const errs = new Map(); let bad = 0;
    for (const yaw of [20, 45, 120, 200, 300]) for (const pitch of [15, 35, 60]) for (const a of e ? [null, 200] : [null]) bad += order(parts, yaw * DEG, pitch * DEG, e, a, errs);
    res.push(`${e ? "exploded" : "assembled"} ${bad} px` + (bad > 60 ? " [" + [...errs].sort((a, b) => b[1] - a[1]).slice(0, 4).map(x => x[1] + " " + x[0]).join(", ") + "]" : "")); }
  console.log(name.padEnd(9), res.join(" | "), "| overlapping parts:", overlaps(parts));
}
