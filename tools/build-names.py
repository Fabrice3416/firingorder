#!/usr/bin/env python3
"""Build the page that explains engine names: fr/noms.html and en/names.html.
Facts checked 15 Dec 2026 (research/nomenclature.md). Main source for the Japanese makers: Motor-Fan (2010 article),
the only one that decodes their letters; Nissan also MotorTrend and Haltech; Mazda's B: SAE magazine, 1999 (20B's B = same rotors as the 13B: Mazda racing page); BMW: two BMW training documents.
Not stated because unsourced: the U of 1LR-GUE, R/E/W one by one in REW, meanings of family letters (RB, JZ, EJ...), "M = Motor", Veyron "16.4 = four turbos".
Run, then stamp-assets.py.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda t: re.sub(r"(?<=\d) (?=\d{3}\b)", " ", html.escape(t, quote=False))
MF = "https://motor-fan.jp/article/782478/"
SAE = "https://robrobinette.com/sae_article.htm"
MZ = "https://newsroom.mazda.com/en/publicity/release/2003/200301/0129e.html"
BMW1 = "https://www.billswebspace.com/MS54B32TrainingModule.pdf"
BMW2 = "https://archive.org/download/BMWTechnicalTrainingDocuments/ST501%20New%20Engine%20Technology/03_BMW%20Engines%20Introduction.pdf"
MT = "https://www.motortrend.com/how-to/1808-the-sr20det"
HAL = "https://www.haltech.com/news-events/whats-so-special-about-nissans-sr20det/"
JAL = "https://jalopnik.com/2085124/why-gm-reuses-engine-codes/"
SSP = "https://static.nhtsa.gov/odi/tsbs/2017/MC-10127901-9999.pdf"
PD = "https://pics.tdiclub.com/data/517/11476VW_TDI_with_PumpeDuse.pdf"
PC = "https://newsroom.porsche.com/en/2022/products/porsche-code-terminology-model-name-in-house-type-number-27464.html"
T911 = "http://web.archive.org/web/20200101184433/https://www.total911.com/technology-explained-mezger-engine/"
FER = "https://cdn.ferrari.com/cms/network/media/pdf/CS_Ferrari_Purosangue_EN.pdf"
FORD = "https://shop.ford.co.uk/products/ford-gtdi-ecoboost-thermostat-11-2017"
BUG = "https://newsroom.bugatti.com/api/en/press-releases/pdf/15-years-of-bugatti-veyron-how-it-all-began"

# Each engine: code pieces (text, kind, fr, en). kind: "d" = describes the engine, "n" = a number in a list, "?" = nobody has published what it means.
ENG = [
 ("2jz-gte", "Toyota", [("2", "n", "2e moteur de la famille", "2nd engine of the family"), ("JZ", "?", "famille (6 en ligne)", "family (inline-6)"), ("G", "d", "double arbre sportif", "sporty twin cam"), ("T", "d", "turbo", "turbo"), ("E", "d", "injection électronique", "electronic injection")], MF),
 ("lfa", "Lexus (Toyota)", [("1", "n", "1er de la famille", "1st of the family"), ("LR", "?", "famille (V10)", "family (V10)"), ("G", "d", "double arbre sportif", "sporty twin cam"), ("U", "?", "non publié", "not published"), ("E", "d", "injection électronique", "electronic injection")], MF),
 ("rb26dett", "Nissan", [("RB", "?", "famille", "family"), ("26", "d", "2,6 litres", "2.6 liters"), ("D", "d", "double arbre à cames", "twin cam"), ("E", "d", "injection électronique", "electronic injection"), ("TT", "d", "deux turbos", "twin turbo")], MF),
 ("sr20det", "Nissan", [("SR", "?", "famille", "family"), ("20", "d", "2,0 litres", "2.0 liters"), ("D", "d", "double arbre à cames", "twin cam"), ("E", "d", "injection électronique", "electronic injection"), ("T", "d", "turbo", "turbo")], MT),
 ("vr38", "Nissan", [("VR", "?", "famille (V comme moteur en V)", "family (V for V engine)"), ("38", "d", "3,8 litres", "3.8 liters"), ("D", "d", "double arbre à cames", "twin cam"), ("E", "d", "injection électronique", "electronic injection"), ("TT", "d", "deux turbos", "twin turbo")], MF),
 ("13b-rew", "Mazda", [("13", "d", "environ 1,3 litre (2 rotors)", "about 1.3 liters (2 rotors)"), ("B", "n", "2e dessin de cette taille, après le 13A", "2nd design of this size, after the 13A"), ("REW", "d", "version à deux turbos séquentiels", "sequential twin-turbo version")], SAE),
 ("20b", "Mazda", [("20", "d", "environ 2,0 litres (3 rotors)", "about 2.0 liters (3 rotors)"), ("B", "n", "mêmes rotors que le 13B", "same rotors as the 13B"), ("REW", "d", "version à deux turbos séquentiels", "sequential twin-turbo version")], MF),
 ("b18c", "Honda", [("B", "?", "famille", "family"), ("18", "d", "1,8 litre", "1.8 liters"), ("C", "n", "3e version de 1,8 litre", "3rd 1.8-liter version")], MF),
 ("f20c", "Honda", [("F", "?", "famille", "family"), ("20", "d", "2,0 litres", "2.0 liters"), ("C", "n", "3e version de 2,0 litres", "3rd 2.0-liter version")], MF),
 ("4g63", "Mitsubishi", [("4", "d", "4 cylindres", "4 cylinders"), ("G", "d", "essence", "petrol"), ("6", "n", "série 6", "series 6"), ("3", "d", "2,0 litres dans cette série", "2.0 liters in this series")], MF),
 ("ej20", "Subaru", [("EJ", "?", "famille", "family"), ("20", "d", "2,0 litres", "2.0 liters")], MF),
 ("s54", "BMW", [("S", "d", "moteur BMW M", "BMW M engine"), ("5", "d", "6 en ligne", "inline-6"), ("4", "n", "numéro dans la famille", "number in the family"), ("B", "d", "essence", "petrol"), ("32", "d", "3,2 litres", "3.2 liters")], BMW1),
 ("ls3", "General Motors", [("L", "d", "option moteur sur le bon de commande", "engine option on the order sheet"), ("S3", "n", "numéro de l'option", "option number")], JAL),
 ("audi5", "Audi", [("DAZA", "n", "code d'une version précise (2,5 TFSI de 400 ch)", "code of one exact version (400 PS 2.5 TFSI)")], SSP),
 ("tdi", "Volkswagen", [("BEW", "n", "code d'une version précise (1,9 TDI de 74 kW)", "code of one exact version (74 kW 1.9 TDI)")], PD),
 ("ecoboost", "Ford", [("M1DA", "n", "code d'une version précise (Focus 125 ch)", "code of one exact version (125 PS Focus)")], FORD),
 ("f136", "Ferrari", [("F136", "n", "numéro de projet, rien à décoder", "project number, nothing to decode")], FER),
 ("mezger", "Porsche", [("M96", "n", "numéro de type du moteur, époque 996", "engine type number, 996 era"), ("/72", "n", "variante (le moteur dit « Mezger »)", "variant (the so-called \"Mezger\" engine)")], T911),
 ("w16", "Bugatti", [("W", "d", "cylindres disposés en W", "cylinders laid out in a W"), ("16", "d", "16 cylindres", "16 cylinders")], BUG),
]
NAMES = {"2jz-gte": "2JZ-GTE", "lfa": "1LR-GUE", "rb26dett": "RB26DETT", "sr20det": "SR20DET", "vr38": "VR38DETT", "13b-rew": "13B-REW", "20b": "20B-REW", "b18c": "B18C", "f20c": "F20C",
         "4g63": "4G63", "ej20": "EJ20", "s54": "S54B32", "ls3": "LS3", "audi5": "DAZA", "tdi": "BEW", "ecoboost": "M1DA", "f136": "F136", "mezger": "M96/72", "w16": "W16"}
HYPHEN = {"2jz-gte": 2, "lfa": 2, "13b-rew": 2, "20b": 2}          # a hyphen goes after this many pieces

T = {
"fr": dict(file="noms.html", other="../en/names.html", parts="pieces.html", nav="Navigation principale", navs=("Moteurs", "Les pièces", "Le son"),
  title="Lire le nom d'un moteur", desc="Que veulent dire 2JZ-GTE, RB26DETT, 13B-REW ou LS3 ? Les noms des moteurs décodés lettre par lettre, marque par marque, avec ce que personne n'a jamais expliqué.",
  eyebrow="Les noms", h1="Lire le nom <em>d'un moteur</em>",
  lead="Derrière 2JZ-GTE ou RB26DETT se cache souvent une petite fiche technique. Mais chaque marque a sa propre règle, et certaines lettres n'ont jamais été expliquées par personne. Voici nos moteurs, décodés lettre par lettre.",
  legend=[("d", "Décrit le moteur"), ("n", "Un rang dans une liste"), ("?", "Sens jamais publié")],
  kinds_t="Quatre façons de nommer un moteur",
  kinds=[("Une mini fiche technique", "Japon, BMW", "Une famille, la cylindrée en décilitres (20 = 2,0 litres), puis des lettres pour la technique : double arbre, injection, turbo."),
         ("Un rang dans une liste", "Honda, Mitsubishi, Mazda", "Certaines lettres ou chiffres ne décrivent rien : ils disent seulement « le 3e de la série ». Le C du B18C n'a rien à voir avec le VTEC."),
         ("Un simple identifiant", "Volkswagen, Audi, Ford, GM", "Quatre lettres qui désignent une version précise, pour les pièces et l'entretien. Il n'y a rien à décoder : un même moteur en porte souvent plusieurs."),
         ("Un numéro de projet", "Porsche, Ferrari", "Un numéro tiré d'une liste interne. Porsche numérote ses projets depuis 1931 : voitures, moteurs, boîtes de vitesses.")],
  cards_t="Nos moteurs, lettre par lettre", src="Source", see="Voir le moteur →",
  traps_t="Les pièges",
  traps=[("La même lettre ne veut pas dire la même chose", "D veut dire double arbre à cames chez Nissan, mais diesel chez BMW et Mitsubishi. Toyota, lui, marque le double arbre avec un G ou un F."),
         ("Un T ne compte pas les turbos", "Chez Nissan, T veut dire un turbo et TT deux turbos. Mais chez Toyota, des moteurs à deux turbos n'ont qu'un T."),
         ("Les lettres de famille ne veulent rien dire", "RB, JZ, EJ ou SR sont des noms de famille. Les explications qui circulent, comme « RB = Response Balance », ne viennent d'aucune source sérieuse."),
         ("Le U du 1LR-GUE reste un mystère", "Toyota l'a utilisé autrefois pour des moteurs dépollués, mais personne n'a publié ce qu'il veut dire sur la LFA."),
         ("Le W de REW non plus", "Mazda utilise RE pour « Rotary Engine ». Pour le W, aucune source. Et le Cosmo avait déjà un 13B-RE à deux turbos : W ne veut donc pas forcément dire « deux turbos ».")],
  names_t="Le code et le nom commercial",
  names=[("EcoBoost", "Un nom commercial de Ford pour la recette turbo + injection directe. Il couvre des moteurs de 3 à 6 cylindres. Le 1,0 litre s'appelait « Fox » chez Ford."),
         ("Coyote", "Le surnom du V8 5.0 de la Mustang. Ford l'utilise lui-même, mais n'a jamais expliqué ce nom, sauf qu'un V8 de course Coyote était exposé dans le hall de ses ingénieurs."),
         ("Mezger", "Le nom d'un ingénieur, Hans Mezger, pas un code. Le moteur de la GT3 porte en fait un numéro M96, comme celui de la Carrera, alors que c'est un tout autre moteur."),
         ("LS", "Les fans parlent de « moteurs LS ». Pour GM, LS1 ou LS3 sont des codes d'option sur le bon de commande : GM a même réutilisé certains codes pour des moteurs sans rapport."),
         ("Veyron 16.4", "16 veut dire 16 cylindres. Le 4 est souvent lu comme « quatre turbos », mais Bugatti explique que ses prototypes étaient numérotés par nombre de cylindres et par version.")],
  sources_t="Sources", sources="Sources : ",
  note="L'explication des codes japonais vient presque entièrement d'un article de Motor-Fan, une revue technique japonaise. Aucun constructeur japonais n'a publié la sienne.",
  cta="Les mots techniques employés ici (double arbre, injection, turbo…) sont expliqués sur la page", cta_link="Les pièces"),
"en": dict(file="names.html", other="../fr/noms.html", parts="parts.html", nav="Main navigation", navs=("Engines", "The parts", "The sound"),
  title="How to read an engine's name", desc="What do 2JZ-GTE, RB26DETT, 13B-REW or LS3 mean? Engine names decoded letter by letter, maker by maker, including what nobody has ever explained.",
  eyebrow="The names", h1="How to read <em>an engine's name</em>",
  lead="Behind 2JZ-GTE or RB26DETT there is often a small spec sheet. But every maker has its own rule, and some letters have never been explained by anyone. Here are our engines, decoded letter by letter.",
  legend=[("d", "Describes the engine"), ("n", "A place in a list"), ("?", "Meaning never published")],
  kinds_t="Four ways to name an engine",
  kinds=[("A mini spec sheet", "Japan, BMW", "A family, the displacement in deciliters (20 = 2.0 liters), then letters for the technology: twin cam, injection, turbo."),
         ("A place in a list", "Honda, Mitsubishi, Mazda", "Some letters or digits describe nothing: they only say \"the 3rd of the series\". The C in B18C has nothing to do with VTEC."),
         ("A plain identifier", "Volkswagen, Audi, Ford, GM", "Four letters that point to one exact version, for parts and servicing. There is nothing to decode: one engine often carries several."),
         ("A project number", "Porsche, Ferrari", "A number from an internal list. Porsche has numbered its projects since 1931: cars, engines, gearboxes.")],
  cards_t="Our engines, letter by letter", src="Source", see="See the engine →",
  traps_t="The traps",
  traps=[("The same letter does not mean the same thing", "D means twin cam at Nissan, but diesel at BMW and Mitsubishi. Toyota marks twin cams with a G or an F."),
         ("A T does not count the turbos", "At Nissan, T means one turbo and TT two. But at Toyota, some twin-turbo engines carry a single T."),
         ("Family letters mean nothing", "RB, JZ, EJ or SR are family names. The explanations going around, such as \"RB = Response Balance\", come from no serious source."),
         ("The U in 1LR-GUE is still a mystery", "Toyota once used it for engines with emission controls, but nobody has published what it means on the LFA."),
         ("So is the W in REW", "Mazda uses RE for \"Rotary Engine\". For the W, no source. And the Cosmo already had a twin-turbo 13B-RE, so W does not necessarily mean \"twin turbo\".")],
  names_t="Code and marketing name",
  names=[("EcoBoost", "A Ford marketing name for the turbo + direct injection recipe. It covers engines from 3 to 6 cylinders. Inside Ford, the 1.0-liter was called \"Fox\"."),
         ("Coyote", "The nickname of the Mustang's 5.0 V8. Ford uses it itself, but has never explained the name, except that a Coyote racing V8 was on display in its engineers' lobby."),
         ("Mezger", "An engineer's name, Hans Mezger, not a code. The GT3's engine actually carries an M96 number, like the Carrera's, although it is a completely different engine."),
         ("LS", "Fans talk about \"LS engines\". For GM, LS1 or LS3 are option codes on the order sheet: GM has even reused some codes for unrelated engines."),
         ("Veyron 16.4", "16 means 16 cylinders. The 4 is often read as \"four turbos\", but Bugatti explains that its prototypes were numbered by cylinder count and version.")],
  sources_t="Sources", sources="Sources: ",
  note="The explanation of the Japanese codes comes almost entirely from one article in Motor-Fan, a Japanese technical magazine. No Japanese maker has published its own.",
  cta="The technical words used here (twin cam, injection, turbo…) are explained on the page", cta_link="The parts"),
}
SRC = {"fr": [(MF, "Motor-Fan — les règles des marques japonaises (japonais)"), (MT, "MotorTrend — le SR20DET"), (HAL, "Haltech — le SR20DET"), (SAE, "SAE Automotive Engineering — le 13B, 1999 (copie)"), (MZ, "Mazda — le nom RENESIS (2003)"),
              (BMW1, "BMW — formation S54B32 (copie)"), (BMW2, "BMW — formation, les codes moteur (copie archivée)"), (JAL, "Jalopnik — les codes de GM"), (SSP, "Audi — document technique 2,5 TFSI (copie NHTSA)"), (PD, "Volkswagen — document technique 1,9 TDI (copie)"),
              (FORD, "Ford — boutique de pièces, Royaume-Uni"), ("https://ophelia.sdsu.edu:8443/ford/03-03-2012/news-center/press-releases-detail/pr-the-50liter-is-back2658-2011-ford-31645.html", "Ford — le 5.0 de 2011 (copie)"), (PC, "Porsche — les numéros de type"), (T911, "Total 911 — le moteur « Mezger » (copie archivée)"), (FER, "Ferrari — dossier Purosangue"), (BUG, "Bugatti — les débuts de la Veyron")],
       "en": [(MF, "Motor-Fan — the Japanese makers' rules (Japanese)"), (MT, "MotorTrend — the SR20DET"), (HAL, "Haltech — the SR20DET"), (SAE, "SAE Automotive Engineering — the 13B, 1999 (copy)"), (MZ, "Mazda — the RENESIS name (2003)"),
              (BMW1, "BMW — S54B32 training (copy)"), (BMW2, "BMW — training, engine codes (archived copy)"), (JAL, "Jalopnik — GM's codes"), (SSP, "Audi — 2.5 TFSI technical document (NHTSA copy)"), (PD, "Volkswagen — 1.9 TDI technical document (copy)"),
              (FORD, "Ford — UK parts shop"), ("https://ophelia.sdsu.edu:8443/ford/03-03-2012/news-center/press-releases-detail/pr-the-50liter-is-back2658-2011-ford-31645.html", "Ford — the 2011 5.0 (copy)"), (PC, "Porsche — type numbers"), (T911, "Total 911 — the \"Mezger\" engine (archived copy)"), (FER, "Ferrari — Purosangue press kit"), (BUG, "Bugatti — how the Veyron began")]}
SRCNAME = {u: n for u, n in SRC["fr"]}, {u: n for u, n in SRC["en"]}
SHORT = {MF: "Motor-Fan", MT: "MotorTrend", SAE: "SAE", BMW1: "BMW", JAL: "Jalopnik", SSP: "Audi", PD: "Volkswagen", FORD: "Ford", FER: "Ferrari", T911: "Total 911", BUG: "Bugatti"}

for lang, t in T.items():
    s = open(os.path.join(ROOT, lang, "mentions-legales.html" if lang == "fr" else "legal.html"), encoding="utf-8").read()
    head = s[:s.index("<header")]
    head = head.replace('<meta name="robots" content="noindex, follow">\n', "")
    head = re.sub(r"<title>.*?</title>", f"<title>{e(t['title'])} — Firing Order</title>", head)
    head = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m[1] + e(t["title"]) + " — Firing Order", head)
    for p in ('name="description"', 'property="og:description"'):
        head = re.sub("(" + p + r' content=")[^"]*', lambda m: m[1] + html.escape(t["desc"]), head)
    fr_url, en_url = "https://firingorder.dev-dynamics.org/fr/noms.html", "https://firingorder.dev-dynamics.org/en/names.html"
    head = re.sub(r'https://firingorder\.dev-dynamics\.org/fr/mentions-legales\.html', fr_url, head)
    head = re.sub(r'https://firingorder\.dev-dynamics\.org/en/legal\.html', en_url, head)
    home = "index.html#moteurs" if lang == "fr" else "index.html#engines"
    header = (f'<header class="bar">\n  <a class="mark" href="index.html">Firing<span>/</span>Order</a>\n'
              f'  <nav class="nav" aria-label="{t["nav"]}"><a href="{home}">{t["navs"][0]}</a><a href="{t["parts"]}">{t["navs"][1]}</a><a href="index.html#{"son" if lang == "fr" else "sound"}">{t["navs"][2]}</a></nav>\n'
              f'  <div class="lang"><a href="{"noms.html" if lang == "fr" else "../fr/noms.html"}"{" aria-current=\"true\"" if lang == "fr" else ""} hreflang="fr">FR</a><a href="{"../en/names.html" if lang == "fr" else "names.html"}"{" aria-current=\"true\"" if lang == "en" else ""} hreflang="en">EN</a></div>\n</header>\n')
    foot = s[s.index("<footer"):]
    legend = "".join(f'<span class="k-{k if k != "?" else "q"}"><i>{"?" if k == "?" else ""}</i>{e(x)}</span>' for k, x in t["legend"])
    kinds = "\n".join(f'    <div><div class="k">0{i + 1} — {e(w)}</div><h3 style="margin:10px 0">{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, w, p) in enumerate(t["kinds"]))
    cards = []
    for slug, maker, pieces, src in ENG:
        cells, rows = [], []
        for i, (txt, k, fr, en) in enumerate(pieces):
            kk = k if k != "?" else "q"
            if HYPHEN.get(slug) == i: cells.append('<span class="dash">-</span>')
            cells.append(f'<b class="pc k-{kk}">{e(txt)}</b>')
            rows.append(f'<li><b class="pc k-{kk}">{e(txt)}</b><span>{e(fr if lang == "fr" else en)}</span></li>')
        cards.append(f'  <article class="code-card"><div class="code-top"><span>{e(maker)}</span><a href="{slug}.html">{t["see"]}</a></div>'
                     f'<div class="code" aria-hidden="true">{"".join(cells)}</div><ul class="code-key" aria-label="{e(NAMES[slug])}">{"".join(rows)}</ul>'
                     f'<p class="code-src">{t["src"]} : <a href="{html.escape(src)}" rel="noopener">{e(SHORT.get(src, ""))}</a></p></article>'.replace(" : <a", ": <a" if lang == "en" else " : <a"))
    traps = "\n".join(f"        <li><b>{e(b)}</b><span>{e(x)}</span></li>" for b, x in t["traps"])
    names = "\n".join(f"      <li><b>{e(b)}</b><span>{e(x)}</span></li>" for b, x in t["names"])
    srcs = " · ".join(f'<a href="{html.escape(u)}" rel="noopener">{e(n)}</a>' for u, n in SRC[lang])
    body = f'''<main>
<section class="section names-head">
  <div class="eyebrow">{t["eyebrow"]}</div>
  <h1 style="margin:14px 0 18px">{t["h1"]}</h1>
  <p class="names-lead">{e(t["lead"])}</p>
  <p class="code-legend">{legend}</p>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 28px">{e(t["kinds_t"])}</h2>
  <div class="why why-2">
{kinds}
  </div>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 28px">{e(t["cards_t"])}</h2>
  <div class="code-grid">
{chr(10).join(cards)}
  </div>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["traps_t"])}</h2>
  <ol class="gripes">
{traps}
  </ol>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["names_t"])}</h2>
  <ul class="name-list">
{names}
  </ul>
  <p class="names-note">{e(t["note"])}</p>
  <p class="sources">{t["sources"]}{srcs}</p>
  <p class="names-note">{e(t["cta"])} <a href="{t["parts"]}">{e(t["cta_link"])}</a>.</p>
</section>
</main>

'''
    open(os.path.join(ROOT, lang, t["file"]), "w", encoding="utf-8").write(head + "<body>\n\n" + header + "\n" + body + foot)
    print("written", lang + "/" + t["file"])

p = os.path.join(ROOT, "sitemap.xml")
s = open(p, encoding="utf-8").read()
if "/fr/noms.html" not in s:
    alt = "".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>\n' for h, u in (("fr", "https://firingorder.dev-dynamics.org/fr/noms.html"), ("en", "https://firingorder.dev-dynamics.org/en/names.html"), ("x-default", "https://firingorder.dev-dynamics.org/en/names.html")))
    add = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-15</lastmod>\n{alt}  </url>\n" for u in ("https://firingorder.dev-dynamics.org/fr/noms.html", "https://firingorder.dev-dynamics.org/en/names.html"))
    open(p, "w", encoding="utf-8").write(s.replace("</urlset>", add + "</urlset>"))
    print("sitemap updated")
