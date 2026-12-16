#!/usr/bin/env python3
"""Build the grouped catalogue (home pages) and the engine-to-engine navigation (engine pages)
from tools/engines.json. Run after adding an engine, then run stamp-assets.py.

Generated blocks sit between HTML comment markers, so re-running replaces them:
  home:   <!-- catalog:start --> ... <!-- catalog:end -->
  engine: <!-- switch:start --> ... <!-- switch:end -->  (after the breadcrumbs)
          <!-- pager:start -->  ... <!-- pager:end -->   (before the closing call-to-action band)
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "tools", "engines.json"), encoding="utf-8"))
CATS = DATA["categories"]
ENG = DATA["engines"]
# Navigation order: grouped by category, in the order the categories are listed.
ORDERED = [e for c in CATS for e in ENG if e["category"] == c["id"]]

T = {
    "fr": {"all": "Tous", "filter": "Filtrer les moteurs", "count": lambda n: f"{n:02d} moteur" + ("s" if n > 1 else ""),
           "available": "Disponible", "switch": "Changer de moteur", "prev": "Moteur précédent", "next": "Moteur suivant",
           "family": "Dans la même famille", "all_link": "Tous les moteurs", "home": "index.html#moteurs",
           "catalogue": lambda n: f"Le catalogue — {n:02d} moteurs", "none": "Aucun moteur ne correspond à ce filtre."},
    "en": {"all": "All", "filter": "Filter the engines", "count": lambda n: f"{n:02d} engine" + ("s" if n > 1 else ""),
           "available": "Available", "switch": "Switch engine", "prev": "Previous engine", "next": "Next engine",
           "family": "Same family", "all_link": "All engines", "home": "index.html#engines",
           "catalogue": lambda n: f"The catalogue — {n:02d} engines", "none": "No engine matches this filter."},
}


def replace_block(s, name, block, anchor_re=None, before=True):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if start in s:
        return re.sub(re.escape(start) + r".*?" + re.escape(end) + r"\n*", lambda _: block, s, flags=re.S)   # eat every newline after it, or each run adds one
    m = re.search(anchor_re, s, re.S)
    assert m, f"anchor for {name} not found"
    i = m.start() if before else m.end()
    return s[:i] + block + s[i:]


def card(e, lang):
    return (f'      <a class="fiche" href="{e["slug"]}.html" data-induction="{e["induction"]}">\n'
            f'        <div class="top"><span>{e["num"]}</span><span class="tag live">{T[lang]["available"]}</span></div>\n'
            f'        <div><div class="maker">{e["maker"]}</div><h3>{e.get("name_" + lang, e["name"])}</h3></div>\n'
            f'        {e["glyph"]}\n'
            f'        {e["dl_" + lang]}\n'
            f'      </a>\n')


def home(lang):
    p = os.path.join(ROOT, lang, "index.html")
    s = open(p, encoding="utf-8").read()
    t = T[lang]
    used = {e["induction"] for e in ENG}
    chips = [f'<button type="button" data-f="all" aria-pressed="true">{t["all"]}</button>'] + [
        f'<button type="button" data-f="{k}" aria-pressed="false">{v[lang]}</button>'
        for k, v in DATA["inductions"].items() if k in used]
    groups = []
    for c in CATS:
        es = [e for e in ENG if e["category"] == c["id"]]
        if not es:
            continue
        groups.append(
            f'  <div class="cat-group" data-cat="{c["id"]}">\n'
            f'    <div class="cat-head"><h3>{c[lang]}</h3><p>{c[lang + "_desc"]}</p><span class="count">{t["count"](len(es))}</span></div>\n'
            f'    <div class="catalog">\n' + "".join(card(e, lang) for e in es) + '    </div>\n  </div>\n')
    block = ("<!-- catalog:start -->\n"
             f'  <div class="cat-filter" role="group" aria-label="{t["filter"]}" hidden>{"".join(chips)}</div>\n'
             + "".join(groups) +
             f'  <p class="cat-none" hidden>{t["none"]}</p>\n'
             "<!-- catalog:end -->\n")
    if "<!-- catalog:start -->" not in s:
        # first run: swap the old flat grid for the generated block
        s = re.sub(r'  <div class="catalog">.*?\n  </div>\n(?=</section>)', lambda _: block, s, count=1, flags=re.S)
    else:
        s = replace_block(s, "catalog", block)
    s = re.sub(r'(<div class="eyebrow">)(Le catalogue|The catalogue) — \d+ (moteurs|engines)(</div>)',
               lambda m: m.group(1) + t["catalogue"](len(ENG)) + m.group(4), s)
    open(p, "w", encoding="utf-8").write(s)


def engine_page(e, lang):
    p = os.path.join(ROOT, lang, e["slug"] + ".html")
    s = open(p, encoding="utf-8").read()
    t = T[lang]
    groups = []
    for c in CATS:
        es = [x for x in ORDERED if x["category"] == c["id"]]
        if not es:
            continue
        links = "".join(
            f'<a href="{x["slug"]}.html"' + (' aria-current="page"' if x is e else "") +
            f'><small>{x["maker"]}</small>{x.get("name_" + lang, x["name"])}</a>' for x in es)
        groups.append(f'<div class="sw-group"><span class="sw-cat">{c[lang]}</span><div class="sw-list">{links}</div></div>')
    switch = ("<!-- switch:start -->\n"
              f'<nav class="engine-switch" aria-label="{t["switch"]}"><span class="sw-label">{t["switch"]}</span>'
              f'<div class="sw-groups">{"".join(groups)}</div></nav>\n'
              "<!-- switch:end -->\n")
    s = replace_block(s, "switch", switch, r'<div class="crumbs">.*?</div>\n', before=False)

    i = ORDERED.index(e)
    prev, nxt = ORDERED[i - 1], ORDERED[(i + 1) % len(ORDERED)]
    cat = next(c for c in CATS if c["id"] == e["category"])
    family = [x for x in ORDERED if x["category"] == e["category"] and x is not e]
    fam = ""
    if family:
        fam = (f'  <p class="pager-family"><b>{t["family"]} ({cat[lang]})</b> : '
               if lang == "fr" else f'  <p class="pager-family"><b>{t["family"]} ({cat[lang]})</b>: ')
        fam += " · ".join(f'<a href="{x["slug"]}.html">{x["maker"]} {x.get("name_" + lang, x["name"])}</a>' for x in family)
        fam += f' · <a href="{t["home"]}">{t["all_link"]}</a></p>\n'
    else:
        fam = f'  <p class="pager-family"><a href="{t["home"]}">{t["all_link"]}</a></p>\n'

    def tile(x, label, cls):
        xc = next(c for c in CATS if c["id"] == x["category"])
        return (f'<a class="{cls}" href="{x["slug"]}.html"><span class="pager-dir">{label}</span>'
                f'<span class="pager-name"><small>{x["maker"]} · {xc[lang]}</small>{x.get("name_" + lang, x["name"])}</span></a>')

    pager = ("<!-- pager:start -->\n"
             f'<nav class="section engine-pager" aria-label="{t["switch"]}">\n'
             f'  <div class="pager-tiles">{tile(prev, "← " + t["prev"], "prev")}{tile(nxt, t["next"] + " →", "next")}</div>\n'
             + fam + "</nav>\n<!-- pager:end -->\n\n")
    s = replace_block(s, "pager", pager, r'<section class="band[^>]*>(?![\s\S]*<section class="band)', before=True)
    open(p, "w", encoding="utf-8").write(s)


for lang in ("fr", "en"):
    home(lang)
    for e in ENG:
        engine_page(e, lang)
print("catalogue:", len(ENG), "engines in", len([c for c in CATS if any(e["category"] == c["id"] for e in ENG)]), "categories")
