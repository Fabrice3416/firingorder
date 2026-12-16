#!/usr/bin/env python3
"""Checks the whole site without a browser:  python3 tools/check-site.py [--external]

Internal: every local link and #anchor exists, every page is in the sitemap (and nothing else), canonical and
hreflang match the file, the FR and EN versions point at each other, ids are unique, asset stamps are current,
no leftover "TODO" or template words.
--external: also fetches every outside link once (status codes; 403/429/202 = the site refuses robots, not dead).
"""
import concurrent.futures, hashlib, html, os, re, sys, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://firingorder.dev-dynamics.org/"
pages = sorted(os.path.join(d, f) for d in ("fr", "en") for f in os.listdir(os.path.join(ROOT, d)) if f.endswith(".html"))
pages += [f for f in os.listdir(ROOT) if f.endswith(".html")]
problems, external = [], {}
text = {p: open(os.path.join(ROOT, p), encoding="utf-8").read() for p in pages}
ids = {p: set(re.findall(r'\sid="([^"]+)"', s)) for p, s in text.items()}
sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
in_map = {l + "index.html" if l.endswith("/") else l for l in re.findall(r"<loc>" + re.escape(BASE) + r"([^<]+)</loc>", sitemap)}
url = lambda p: BASE + (p[:-10] if p.endswith("index.html") else p)          # index pages are canonical as their folder

for p, s in text.items():
    d = os.path.dirname(p)
    dup = [i for i in set(re.findall(r'\sid="([^"]+)"', s)) if len(re.findall(rf'\sid="{re.escape(i)}"', s)) > 1]
    if dup: problems.append(f"{p}: duplicate ids {dup}")
    for href in re.findall(r'href="([^"]+)"', s):
        href = html.unescape(href)
        if href.startswith(("http://", "https://")):
            if not href.startswith(BASE): external.setdefault(href, set()).add(p)
            continue
        if href.startswith(("mailto:", "data:")): continue
        path, _, anchor = href.partition("#")
        path = path.split("?")[0]
        target = (path.lstrip("/") if path.startswith("/") else os.path.normpath(os.path.join(d, path))) if path else p
        if target.endswith("/") or os.path.isdir(os.path.join(ROOT, target)): target = os.path.join(target, "index.html")
        if path and not os.path.exists(os.path.join(ROOT, target)):
            problems.append(f"{p}: missing file {href}"); continue
        if anchor and target.endswith(".html") and anchor not in ids.get(target, set()):
            problems.append(f"{p}: missing anchor {href}")
    for m in re.finditer(r'(?:src|href)="((?:\.\./|/)assets/([\w.-]+\.(?:js|css)))\?v=([0-9a-f]+)"', s):
        f = os.path.join(ROOT, "assets", m[2])
        if hashlib.sha256(open(f, "rb").read()).hexdigest()[:8] != m[3]: problems.append(f"{p}: stale stamp {m[2]}")
    if re.search(r'(?:src|href)="\.\./assets/[\w.-]+\.(?:js|css)"', s): problems.append(f"{p}: unstamped asset")
    if p.startswith(("fr/", "en/")):
        if "noindex" not in s:
            canon = re.search(r'rel="canonical" href="([^"]+)"', s)
            if not canon or canon[1] != url(p): problems.append(f"{p}: canonical {canon and canon[1]}")
            if p not in in_map: problems.append(f"{p}: not in sitemap")
            alts = dict(re.findall(r'rel="alternate" hreflang="(fr|en)" href="([^"]+)"', s))
            for lang in ("fr", "en"):
                other = alts.get(lang, "").replace(BASE, "")
                other = other + "index.html" if other.endswith("/") else other
                if not other or other not in text: problems.append(f"{p}: hreflang {lang} -> {other or 'none'}"); continue
                back = dict(re.findall(r'rel="alternate" hreflang="(fr|en)" href="([^"]+)"', text[other]))
                if back.get(p[:2], "") != url(p): problems.append(f"{p}: {other} does not point back")
        if re.search(r"\bTODO\b|XXX|lorem", s): problems.append(f"{p}: leftover placeholder")
for loc in in_map:
    if loc not in text: problems.append(f"sitemap: {loc} has no file")

print(f"{len(pages)} pages, {len(external)} outside links")
print("\n".join(problems) or "internal: no problem")

if "--external" in sys.argv:
    def get(u):
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/130 link-check", "Range": "bytes=0-4096"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r: return u, r.status
        except urllib.error.HTTPError as e: return u, e.code
        except Exception as e: return u, type(e).__name__
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        res = list(ex.map(get, sorted(external)))
    bad = [(c, u) for u, c in res if c not in (200, 206)]
    for c, u in sorted(bad, key=lambda x: str(x[0])):
        kind = "refuses robots" if c in (401, 403, 429, 202, 999) else "CHECK"
        print(f"{c}\t{kind}\t{u}\t<- {', '.join(sorted(external[u]))[:120]}")
    print(f"{len(res) - len(bad)} ok, {len(bad)} not ok")
