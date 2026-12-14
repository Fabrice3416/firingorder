// Opens engine pages in headless Chrome and checks that they work.
//   node tools/test-page.mjs f136 tdi            (FR and EN, desktop and phone)
//   node tools/test-page.mjs f136 --shots /dir   (also saves screenshots)
// Checks: no script error, no sideways overflow on a phone, the engine starts, revs on the pedal, and
// changes gear; view buttons reachable.
import fs from "fs";
import os from "os";
import path from "path";
import { spawn } from "child_process";
import { fileURLToPath } from "url";
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2), si = args.indexOf("--shots"), SHOTS = si >= 0 ? args.splice(si, 2)[1] : null;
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
  for (const slug of args) for (const lang of ["fr", "en"]) for (const [dev, w, h] of [["desktop", 1400, 900], ["phone", 360, 780]]) {
    const p = await open(`http://127.0.0.1:${web}/${lang}/${slug}.html`, w, h), phone = w < 600;
    await p.shot(`${slug}-${lang}-${dev}-top`);
    let over = await p.ev("document.documentElement.scrollWidth - document.documentElement.clientWidth");
    await p.ev("document.querySelector('.stage').scrollIntoView({ block: 'start' })"); await wait(600);
    const btn = await p.ev("['b-assembled','b-exploded','b-reset'].every(i => { const b = document.getElementById(i), r = b.getBoundingClientRect(); return document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2) === b })");
    await p.ev(`document.querySelector('${phone ? ".dock .d-start" : "#b-start"}').click()`); await wait(2000);
    const rpm = () => p.ev("Number(document.getElementById('rpm-read').textContent.replace(/\\D/g, ''))"), idle = await rpm();
    const sel = phone ? ".dock .pedal" : "#b-gas";
    if (!phone) await p.ev("document.getElementById('b-gas').scrollIntoView({ block: 'center' })");
    const [x, y] = await p.ev(`(() => { const r = document.querySelector('${sel}').getBoundingClientRect(); return [r.left + r.width * .97, r.top + r.height / 2] })()`);
    const mouse = type => p.send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 });
    await mouse("mousePressed"); await wait(2800); const top = await rpm(); await p.shot(`${slug}-${lang}-${dev}-rev`); await mouse("mouseReleased"); await wait(300);
    await p.ev("document.querySelector('.drive-mode button[data-d=\"1\"]').click()"); await mouse("mousePressed"); await wait(7000);
    const gear = await p.ev("document.querySelector('.gear-read').textContent"); over = Math.max(over, await p.ev("document.documentElement.scrollWidth - document.documentElement.clientWidth")); await mouse("mouseReleased");
    const ok = over <= 0 && btn && top > idle * 2 && !p.errs.length && !/^(1e|Gear 1|N)\b/.test(gear);
    if (!ok) failed++;
    console.log(ok ? "ok  " : "FAIL", slug, lang, dev.padEnd(7), `idle ${idle}, full ${top}, after 7 s ${gear}`, over > 0 ? `overflow ${over}px` : "", btn ? "" : "view buttons covered", p.errs.join(" ; "));
    p.close();
  }
} finally { server.kill(); chrome.kill(); await wait(500); fs.rmSync(profile, { recursive: true, force: true }); }
process.exit(failed ? 1 : 0);
