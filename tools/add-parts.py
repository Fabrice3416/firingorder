#!/usr/bin/env python3
"""Add an engine's examples and new words to the parts pages (run once per engine).

    python3 tools/add-parts.py sr20det       reads PARTS in tools/content/sr20det.py

PARTS = {"fr": {"seen": {part id: text}, "terms": [(term to insert after, new term, definition)]}, "en": {...}}
"""
import html, os, re, runpy, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = runpy.run_path(os.path.join(ROOT, "tools", "content", sys.argv[1] + ".py"))
e = html.escape
for lang, f, lbl, sep in (("fr", "fr/pieces.html", "Sur nos moteurs", " : "), ("en", "en/parts.html", "On our engines", ": ")):
    d, page, name = m["PARTS"][lang], m["SLUG"] + ".html", m["C"][lang]["name"]
    s = open(os.path.join(ROOT, f), encoding="utf-8").read()
    assert f'"{page}"' not in s, f"{page} is already on {f}"
    for part, text in d["seen"].items():
        a = re.search(rf'<article class="entry" id="{part}".*?</article>', s, re.S)[0]
        li = f'<li><a href="{page}">{name}</a>{sep}{e(text)}</li>'
        box = f'\n      <div class="seen"><span class="lbl">{lbl}</span><ul>{li}</ul></div><!-- /seen -->'
        if 'class="seen"' in a:
            b = a.replace("</ul></div><!-- /seen -->", li + "</ul></div><!-- /seen -->", 1)
        else:
            b = re.sub(r'\n\s*<div class="listen"', lambda k: box + k[0], a, count=1)
            if b == a:                                   # parts without a sound demo
                b = re.sub(r"\n    </div>\s*</article>$", lambda k: box + k[0], a)
        assert b != a, (f, part)
        s = s.replace(a, b, 1)
    for after, term, text in d["terms"]:
        s, n = re.subn(rf"<dt>{re.escape(e(after))}</dt><dd>.*?</dd></div>", lambda k: k[0] + f"\n      <div><dt>{e(term)}</dt><dd>{e(text)}</dd></div>", s, count=1)
        assert n == 1, (f, "term not found", after)
    s = re.sub(r'<details class="words-group".*?</details>', lambda k: re.sub(r"<span>\d+</span></summary>", f'<span>{k[0].count("<dt>")}</span></summary>', k[0], count=1), s, flags=re.S)
    open(os.path.join(ROOT, f), "w", encoding="utf-8").write(s)
    print(f, sum(map(int, re.findall(r"<span>(\d+)</span></summary>", s))), "words")
