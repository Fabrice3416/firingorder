#!/usr/bin/env python3
"""Create fr/<slug>.html and en/<slug>.html from an existing engine page and a content file.

    python3 tools/new-engine.py mezger        reads tools/content/mezger.py

The content file defines TEMPLATE (slug of the page to copy), SLUG, FORBIDDEN (words of the old engine
that must not survive) and C = {"fr": {...}, "en": {...}}. Also adds both pages to sitemap.xml.
Then add the engine to tools/engines.json and run build-nav.py and stamp-assets.py.
"""
import html, os, re, runpy, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = runpy.run_path(os.path.join(ROOT, "tools", "content", sys.argv[1] + ".py"))
SLUG, TEMPLATE, C = m["SLUG"], m["TEMPLATE"], m["C"]
e = lambda t: re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00a0", html.escape(t, quote=False))   # thousands never split across lines
link = lambda u, t, cls="": f'<a {cls}href="{html.escape(u)}" rel="noopener">{e(t)}</a>'
WORDS = {"fr": ("Moteurs", "Fiche technique", "Réputation", "Sources : ", "En détail", "Ce qu'il faut savoir en plus"),
         "en": ("Engines", "Spec sheet", "Reputation", "Sources: ", "In detail", "More worth knowing")}


def sub(pattern, repl, s, flags=re.S):
    out, n = re.subn(pattern, lambda mo: repl(mo) if callable(repl) else repl, s, count=1, flags=flags)
    assert n == 1, f"not found: {pattern[:70]}"
    return out


for lang in ("fr", "en"):
    c, w = C[lang], WORDS[lang]
    s = open(os.path.join(ROOT, lang, TEMPLATE + ".html"), encoding="utf-8").read()
    # old generated navigation goes; build-nav.py writes it again
    s = re.sub(r"<!-- (switch|pager):start -->.*?<!-- \1:end -->\n*", "", s, flags=re.S)
    s = s.replace(TEMPLATE + ".html", SLUG + ".html")
    s = re.sub(r'<body data-engine="[^"]*">', f'<body data-engine="{c["engine"]}">', s)   # the template's profile key can differ from its slug
    s = sub(r"<title>.*?</title>", f"<title>{e(c['title'])} — Firing Order</title>", s)
    s = sub(r'(property="og:title" content=")[^"]*', lambda o: o[1] + e(c["title"]) + " — Firing Order", s)
    for p in ('name="description"', 'property="og:description"'):
        s = sub("(" + p + r' content=")[^"]*', lambda o: o[1] + html.escape(c["desc"]), s)
    s = sub(r'<div class="crumbs">.*?</div>', f'<div class="crumbs"><a href="index.html">{w[0]}</a> / {c["maker"]} / {c["name"]}</div>', s)
    rows = "".join(f'    <div class="row"><span>{e(k)}</span><span>{e(v)}</span></div>\n' for k, v in c["specs"])
    s = sub(r'<section class="engine-head">.*?</section>', f'''<section class="engine-head">
  <div>
    <div class="eyebrow"><b>{c["num"]}</b> — {e(c["years"])}</div>
    <h1 style="margin-top:14px">{c["name"]}</h1>
    <div class="sub">{e(c["sub"])}</div>
    <p style="max-width:52ch;font-size:18px;margin-top:18px">{e(c["intro"])}</p>
  </div>
  <div class="specs">
    <div class="title"><span>{w[1]}</span><span>{e(c["spec_title"])}</span></div>
{rows}  </div>
</section>''', s)
    seg = lambda label, mod, opts: (f'        <div class="lab-group"><span class="lab-label">{e(label)}</span><div class="seg" data-mod="{mod}">' +
        "".join(f'<button type="button" data-v="{v}"' + (' aria-pressed="true"' if i == 0 else "") + f">{e(t)}</button>" for i, (v, t) in enumerate(opts)) + "</div></div>")
    s = sub(r'(<div class="lab-groups">\n).*?(\n      </div>\n      <div class="lab-read")', lambda o: o[1] + "\n".join(seg(*g) for g in c["lab"]) + o[2], s)
    s = sub(r'(id="lab-read">)[^<]*', lambda o: o[1] + e(c["lab_read"]), s)
    s = sub(r'(id="stage-note">)[^<]*', lambda o: o[1] + e(c["note"]), s)
    s = sub(r'(id="target-read">)[^<]*', lambda o: o[1] + c["idle"][1], s)
    s = sub(r'id="rpm" min="\d+" max="\d+" step="50" value="\d+"', f'id="rpm" min="{c["idle"][0]}" max="{c["idle"][2]}" step="50" value="{c["idle"][0]}"', s)
    why = "\n".join(f'    <div><div class="k">0{i + 1} — {e(k)}</div><h3 style="margin:10px 0">{e(h)}</h3><p>{e(t)}</p></div>' for i, (k, h, t) in enumerate(c["why"]))
    s = sub(r'<section class="section">\n  <div class="eyebrow">(?:Réputation|Reputation)</div>.*?</section>', f'''<section class="section">
  <div class="eyebrow">{w[2]}</div>
  <h2 style="margin:10px 0 28px">{e(c["why_title"])}</h2>
  <div class="why">
{why}
  </div>
</section>''', s)
    s = sub(r'(<ol class="gripes">\n).*?(\n      </ol>)', lambda o: o[1] + "\n".join(f"        <li><b>{e(b)}</b><span>{e(t)}</span></li>" for b, t in c["gripes"]) + o[2], s)
    s = sub(r'(<ol class="timeline">\n).*?(\n      </ol>)', lambda o: o[1] + "\n".join(f'        <li><span class="year">{e(y)}</span><p>{e(t)}</p></li>' for y, t in c["timeline"]) + o[2], s)
    s = sub(r'<p class="sources">.*?</p>', f'<p class="sources">{w[3]}' + " · ".join(link(u, t) for u, t in c["sources"]) + "</p>", s)
    facts = "".join(f'      <li><b>{e(b)}</b><span>{e(t)} ' + link(u, l, 'class="src" ') + "</span></li>\n" for b, t, u, l in c["facts"])
    s = sub(r'[ ]*<div class="more">.*?</div><!-- /more -->\n', f'  <div class="more">\n    <div class="eyebrow">{w[4]}</div>\n    <h3>{w[5]}</h3>\n    <ul>\n{facts}    </ul>\n  </div><!-- /more -->\n', s)
    papers = "".join(f'      <li>{link(u, t)}<span class="meta">{e(meta)}</span><span class="what">{e(what)}</span></li>\n' for u, t, meta, what in c["papers"])
    s = sub(r'(<div class="papers">.*?<ol>\n).*?(    </ol>)', lambda o: o[1] + papers + o[2], s)
    s = sub(r'(<div class="papers">.*?<p class="lead">)[^<]*', lambda o: o[1] + e(c["papers_lead"]), s)
    for src, text in c["sound"].items():
        s = sub(rf'(data-src="{src}".*?<div class="name">[^<]*</div><p>)[^<]*', lambda o: o[1] + e(text), s)
    for old in m["FORBIDDEN"]:
        assert old not in s, f"{lang}: '{old}' left over from {TEMPLATE}: …{s[max(0, s.index(old) - 80):s.index(old) + 40]}"
    open(os.path.join(ROOT, lang, SLUG + ".html"), "w", encoding="utf-8").write(s)
    print("written", f"{lang}/{SLUG}.html")

p = os.path.join(ROOT, "sitemap.xml")
s = open(p, encoding="utf-8").read()
if f"/{SLUG}.html" not in s:
    blocks = re.findall(r"  <url>\n    <loc>[^<]*/" + re.escape(TEMPLATE) + r"\.html</loc>.*?</url>\n", s, re.S)
    assert len(blocks) == 2
    s = s.replace(blocks[1], blocks[1] + "".join(b.replace(TEMPLATE + ".html", SLUG + ".html") for b in blocks))
    open(p, "w", encoding="utf-8").write(s)
    print("sitemap updated")
