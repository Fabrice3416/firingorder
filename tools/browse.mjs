// Runs a small script against the site in headless Chrome (for checks and screenshots).
//   node tools/browse.mjs steps.js [--shots dir]
// steps.js is the body of an async function that receives open(url, width, height), wait(ms), web (the local port) and SHOTS.
// open() returns { ev(expression), send(method, params), shot(name), errs, close() }.
// (Below: the same helpers as test-page.mjs.)
import fs from "fs";
import os from "os";
import path from "path";
import { spawn } from "child_process";
import { fileURLToPath } from "url";
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2), STEPS = fs.readFileSync(args.shift(), "utf8"), si = args.indexOf("--shots"), SHOTS = si >= 0 ? args.splice(si, 2)[1] : null;
const web = 8790, dbg = 9390, wait = ms => new Promise(r => setTimeout(r, ms));
const profile = fs.mkdtempSync(path.join(os.tmpdir(), "fo-test-"));
const server = spawn("python3", ["-m", "http.server", String(web), "--bind", "127.0.0.1"], { cwd: ROOT, stdio: "ignore" });
const chrome = spawn("google-chrome", ["--headless=new", "--no-first-run", "--autoplay-policy=no-user-gesture-required", `--user-data-dir=${profile}`, `--remote-debugging-port=${dbg}`, "about:blank"], { stdio: "ignore" });
let failed = 0;
async function open(url, w, h) {
  const t = await (await fetch(`http://127.0.0.1:${dbg}/json/new?about:blank`, { method: "PUT" })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl), pend = {}, errs = []; let id = 0;
  ws.onmessage = m => { const d = JSON.parse(m.data); if (pend[d.id]) pend[d.id](d);
    if (d.method === "Runtime.exceptionThrown") errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
    if (d.method === "Log.entryAdded" && d.params.entry.level === "error") errs.push(d.params.entry.text + " " + (d.params.entry.url || "")); };
  await new Promise(r => ws.onopen = r);
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async e => (await send("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true, userGesture: true })).result.result?.value;
  await send("Runtime.enable"); await send("Log.enable"); await send("Page.enable");
  await send("Page.addScriptToEvaluateOnNewDocument", { source: "try { localStorage.setItem('fo-consent', JSON.stringify({ analytics: false, at: Date.now() })) } catch {}" });
  await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 });
  await send("Page.navigate", { url }); await wait(2200);
  const shot = async name => { if (SHOTS) fs.writeFileSync(path.join(SHOTS, name + ".png"), Buffer.from((await send("Page.captureScreenshot", { format: "png" })).result.data, "base64")); };
  return { send, ev, errs, shot, close: () => ws.close() };
}
try {
  for (let i = 0; i < 40; i++) { try { await fetch(`http://127.0.0.1:${dbg}/json/version`); break; } catch { await wait(250); } }
  await new (Object.getPrototypeOf(async function () {}).constructor)("open", "wait", "web", "SHOTS", STEPS)(open, wait, web, SHOTS);
} finally { server.kill(); chrome.kill(); await wait(500); fs.rmSync(profile, { recursive: true, force: true }); }
process.exit(failed ? 1 : 0);
