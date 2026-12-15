# Mazda 20B-REW (Eunos Cosmo). Facts checked 15 Dec 2026 (Mazda pages and technical review, Mazda patent, SAE, Japanese recall register,
# catalogue databases Carsensor and Goo-net, Best Car, Option; no Wikipedia).
# Not shown because unsourced: idle speed, engine weight, rotor order (only the 120-degree interval is sure), 20B/13B production split.
# Redline, boost and turbo changeover come from one road test (AutoSpeed, 2002): attributed. Compression 9.0 from one catalogue database.
# Traps: 1,962 cc (not 1,942). 787B = R26B and 767 = 13J, never the 20B. "First GPS car" only as "fitted at the factory".
TEMPLATE, SLUG = "13b-rew", "20b"
FORBIDDEN = ["Spirit R", "Plan Zéro", "Zero Plan", "1 308", "1,308", 'data-v="r2" aria-pressed="true"', "FD3S"]
MZ = "https://www.mazda.com/en/about/history/greatcar/cosmo/"
M100 = "https://www2.mazda.com/en/100th/cars/detail_017_eunoscosmo4th.html"
M2M = "https://newsroom.mazda.com/en/publicity/release/2023/202310/231030b.html"
MRE = "https://www.mazda.com/en/experience/mspr/motorsports/lemans/r26b/"
MLM = "https://www.mazda.com/en/experience/mspr/motorsports/lemans/"
MEP = "https://www.mazda.com/en/experience/mspr/motorsports/lemans/episode/"
MTR = "https://www.mazda.com/contentassets/7cb07cf691be433c90d4332fca2694e1/files/2003_no002.pdf"
PAT = "https://patents.google.com/patent/US4729726A/en"
MLIT = "https://renrakuda.mlit.go.jp/renrakuda/recallpdf/1105920.pdf"
CS = "https://www.carsensor.net/catalog/mazda/eunos_cosmo/F001/M001G001/"
GX = "https://www.goo-net-exchange.com/catalog/EUNOS__EUNOS_COSMO/3000107"
BC1 = "https://bestcarweb.jp/feature/column/146343"
BC2 = "https://bestcarweb.jp/usedcar/255888"
BC4 = "https://bestcarweb.jp/feature/column/846887"
BCOV = "https://bestcarweb.jp/feature/column/340222"
OPT = "https://motor-fan.jp/article/1599463/"
MF8C = "https://motor-fan.jp/article/165418/"
PIO = "https://global.pioneer/en/corp/info/history/chronology/archives/1990/"
JNC = "https://japanesenostalgiccar.com/mitsubishi-electric-mazda-eunos-cosmo-jc-ccs-gps/"
AS = "https://web.archive.org/web/20191018094531/http://www.autospeed.com/cms/A_111418/article.html"
PAPERS = [("https://doi.org/10.4271/910624", "Development of Sequential Twin Turbo System for Rotary Engine", "S. Tashima, T. Tadokoro, H. Okimoto, Y. Niwa (Mazda) · SAE 910624, 1991",
           "Le système à deux turbos de la Cosmo, expliqué par Mazda. Payant, résumé gratuit.", "The Cosmo's two-turbo system, explained by Mazda. Paywalled, free abstract."),
          (MTR, "Construction and History of Rotary Engine (ロータリエンジンの構造と歴史)", "S. Kambara et al. (Mazda) · Mazda Technical Review 21, 2003 (japonais / Japanese)",
           "L'histoire du rotatif par Mazda, avec le trois rotors et l'arbre en deux parties. Gratuit.", "Mazda's history of the rotary, with the three-rotor and the two-piece shaft. Free."),
          ("https://doi.org/10.4271/890325", "Noise and Vibration Reduction Technology for Rotary Engine", "T. Kita, H. Ozeki, T. Tadokoro, N. Kurio (Mazda) · SAE 890325, 1989",
           "Le bruit et les vibrations d'un rotatif, et comment Mazda les réduit. Payant.", "A rotary's noise and vibration, and how Mazda reduces them. Paywalled."),
          ("https://doi.org/10.4271/920309", "Mazda 4-Rotor Rotary Engine for the Le Mans 24-Hour Endurance Race", "R. Shimizu, T. Tadokoro, T. Nakanishi, J. Funamoto (Mazda) · SAE 920309, 1992",
           "Le grand frère à quatre rotors, vainqueur au Mans. Payant.", "The four-rotor big brother that won Le Mans. Paywalled.")]
AC, AA = " (copie archivée)", " (archived copy)"

C = {
"fr": dict(
  engine="20b", maker="Mazda", name="20B-REW", num="19", years="Mazda · 1990 – 1995", title="Mazda 20B-REW (Eunos Cosmo)",
  desc="Le 20B-REW de la Mazda Eunos Cosmo éclaté pièce par pièce : le seul rotatif à trois rotors jamais vendu, deux turbos, 280 ch. Ses forces, ses défauts et son son.",
  sub="Rotatif 3 rotors · 2,0 L · biturbo séquentiel",
  intro="Le seul moteur rotatif à trois rotors qu'un constructeur ait vendu dans une voiture de série. Mazda a repris les rotors du 13B, en a ajouté un troisième, puis deux turbos. Il équipait l'Eunos Cosmo, un grand coupé de luxe qui avait aussi le premier GPS monté en usine.",
  spec_title="280 ch · Eunos Cosmo 20B Type E CCS (1990)",
  specs=[("Architecture", "Rotatif, 3 rotors"), ("Cylindrée", "3 × 654 cm³ = 1 962 cm³"), ("Rotors", "Ceux du 13B"), ("Compression", "9,0 : 1"), ("Puissance", "280 ch à 6 500 tr/min"),
         ("Couple", "402 N·m à 3 000 tr/min"), ("Explosions", "Une tous les tiers de tour"), ("Boîte", "Automatique 4 rapports"), ("Consommation officielle", "16,4 L/100 km · cycle japonais 10 modes")],
  lab=[("Nombre de rotors", "cyl", [("r3", "3"), ("r2", "2"), ("r4", "4")]), ("Suralimentation", "turbo", [("biseq", "Bi-séq."), ("simple", "Simple"), ("aucune", "Aucune")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : rotatif 3 rotors · une explosion tous les tiers de tour · biturbo séquentiel · échappement d'origine",
  note="Vue 3D · Mazda 20B-REW d'origine (Eunos Cosmo)", idle=(800, "800 tr/min", 6500),
  why_title="Pourquoi il est unique",
  why=[("La douceur", "Plus doux qu'un V8", "Selon les ingénieurs de Mazda, les à-coups d'un trois rotors sont plus faibles que ceux d'un V8, et proches de ceux d'un V12."),
       ("Le couple", "402 N·m dès 3 000 tr/min", "La puissance est bloquée à 280 ch par l'accord des constructeurs japonais. Le couple, lui, dépasse de 37 % celui du 13B de la même voiture."),
       ("La série", "Le seul jamais vendu", "Aucun autre constructeur n'a vendu de voiture à trois rotors. Mazda n'en a pas fait d'autre.")],
  gripes=[("Gourmand", "16,4 L/100 km officiels. Pendant son essai de 1990, Best Car a mesuré 40 L/100 km. Un propriétaire de longue date parle plutôt de 14 à 25 L/100 km."),
          ("Trop de couple pour la voiture", "Les roues patinaient au départ pendant l'essai de Best Car, et le châssis manquait de capacités selon le journaliste. La boîte était une automatique à 4 rapports, sans autre choix."),
          ("Très cher", "5,3 millions de yens pour la version haut de gamme en 1990, contre 4,45 millions pour une Skyline GT-R."),
          ("Une vie de propriétaire", "Un propriétaire interrogé par Best Car, 182 000 km en 21 ans : moteur refait après une fuite d'eau dans les chambres, soupape de décharge cassée deux fois, beaucoup de pièces qui ne se fabriquent plus. C'est une seule voiture, pas une statistique."),
          ("Un rappel", "En 1999, les 8 853 Cosmo ont été rappelées au Japon : un relais de climatisation pouvait brûler et, au pire, prendre feu.")],
  timeline=[("1986", "Le premier trois rotors de Mazda court au Mans dans la 757. Mazda l'appelle alors 13G."),
            ("1987", "La 757 termine 7e aux 24 Heures du Mans, le meilleur résultat d'une voiture japonaise à l'époque."),
            ("1990", "L'Eunos Cosmo sort en avril, avec le 20B-REW ou le 13B-REW, et le premier GPS monté en usine."),
            ("1991", "Mazda présente son système à deux turbos séquentiels aux ingénieurs de la SAE, en février."),
            ("1995", "Fin de la production en août. Les dernières voitures sont vendues en juin 1996."),
            ("1999", "Rappel de toutes les Cosmo au Japon pour un relais de climatisation : 8 853 voitures, les deux moteurs confondus.")],
  sources=[(MZ, "Mazda — la Cosmo"), (M100, "Mazda — 100 ans, l'Eunos Cosmo"), (M2M, "Mazda — 2 millions de rotatifs (2023)"), (MRE, "Mazda — les rotatifs de course"), (MLM, "Mazda — résultats au Mans"), (MEP, "Mazda — histoires du Mans"),
           (MTR, "Mazda — revue technique 2003 (japonais)"), (PAT, "Mazda — brevet de l'arbre en deux parties"), (MLIT, "Ministère japonais des Transports — rappel de 1999 (japonais)"), (CS, "Carsensor — fiche du 20B (japonais)"), (GX, "Goo-net — fiche du 20B"),
           (BC1, "Best Car — l'Eunos Cosmo (japonais)"), (BC4, "Best Car — l'essai de 1990 (japonais)"), (BCOV, "Best Car — un propriétaire (japonais)"), (OPT, "Option — la technique de la Cosmo (japonais)"), (PIO, "Pioneer — chronologie 1990"), (JNC, "Japanese Nostalgic Car — le GPS de la Cosmo"), (AS, "AutoSpeed — essai de 2002" + AC)],
  facts=[("Un arbre coupé en deux", "Les trois parties excentriques de l'arbre sont décalées de 120°. Un arbre d'une seule pièce ne passe pas à travers le pignon du rotor du milieu : Mazda l'a donc fait en deux morceaux, emboîtés par un cône.", PAT, "Mazda — le brevet"),
         ("Les pièces du 13B", "Les rotors et leurs carters sont les mêmes que ceux du 13B. Mazda en ajoute simplement un troisième : 3 × 654 cm³.", MRE, "Mazda — les rotatifs de course"),
         ("Né au Mans", "Le trois rotors a couru avant d'arriver sur la route, dans la Mazda 757 de 1986.", MLM, "Mazda — résultats au Mans"),
         ("Reconnu à l'oreille", "En 1986, les chronométreurs du Mans repéraient la 757 au son de son échappement, différent de tous les autres.", MEP, "Mazda — histoires du Mans"),
         ("Le premier GPS d'usine", "Avril 1990 : la Cosmo a un GPS monté en usine, fabriqué par Mitsubishi Electric. Le premier GPS à ajouter soi-même, chez Pioneer, arrive deux mois plus tard.", PIO, "Pioneer — chronologie 1990"),
         ("Perdue dans le Pacifique", "Il y avait peu de satellites en 1990. Best Car raconte une Cosmo affichée au milieu de l'océan alors qu'elle roulait sur l'autoroute.", BC1, "Best Car — l'Eunos Cosmo (japonais)"),
         ("Un écran tactile en 1990", "Le GPS, la radio et la climatisation se commandaient sur un écran tactile, l'ancêtre de ceux d'aujourd'hui selon Best Car.", BC1, "Best Car — l'Eunos Cosmo (japonais)"),
         ("Deux turbos de tailles différentes", "Selon Option, un premier turbo Hitachi est fait pour réagir vite, le second pour le débit. Le second tourne déjà un peu avant d'entrer en action, pour un relais en douceur.", OPT, "Option — la technique de la Cosmo (japonais)"),
         ("Le second turbo vers 4 000 tr/min", "C'est ce qu'a relevé AutoSpeed en 2002, avec une pression maximale d'environ 0,6 bar. Mazda n'a pas publié ces chiffres.", AS, "AutoSpeed — essai de 2002" + AC),
         ("Un hommage au Mans... à quatre rotors", "En 1991, la Cosmo Type SX fête la victoire de la 787B au Mans. Mais la 787B avait un moteur à quatre rotors, le R26B, pas le 20B.", MRE, "Mazda — les rotatifs de course")],
  papers_lead="Trois articles de Mazda sur ce moteur ou ses techniques, et un sur son grand frère de course. La revue technique de Mazda est gratuite.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Trois rotors, trois explosions par tour d'arbre, une tous les tiers de tour : autant qu'un 6 cylindres au même régime, mais sans aucune soupape.",
         "admission": "Deux turbos et un échangeur : on entend surtout l'air aspiré et le souffle des turbos.",
         "distribution": "",
         "turbos": "Un turbo d'abord, puis le second le rejoint vers 4 000 tr/min selon AutoSpeed. Le relais est presque imperceptible.",
         "echappement": "Trois carters, trois sorties d'échappement. Au Mans, c'est à ce son qu'on reconnaissait la Mazda."}),
"en": dict(
  engine="20b", maker="Mazda", name="20B-REW", num="19", years="Mazda · 1990 – 1995", title="Mazda 20B-REW (Eunos Cosmo)",
  desc="The Mazda Eunos Cosmo's 20B-REW exploded piece by piece: the only three-rotor rotary ever sold, two turbos, 280 PS. Its strengths, its faults and its sound.",
  sub="3-rotor rotary · 2.0 L · sequential twin-turbo",
  intro="The only three-rotor rotary engine a maker has ever sold in a production car. Mazda took the 13B's rotors, added a third one, then two turbos. It powered the Eunos Cosmo, a big luxury coupé that also had the first factory-fitted GPS.",
  spec_title="280 PS · 1990 Eunos Cosmo 20B Type E CCS",
  specs=[("Layout", "Rotary, 3 rotors"), ("Displacement", "3 × 654 cc = 1,962 cc"), ("Rotors", "Those of the 13B"), ("Compression", "9.0 : 1"), ("Power", "280 PS (276 hp) at 6,500 rpm"),
         ("Torque", "402 N·m at 3,000 rpm"), ("Combustions", "One every third of a turn"), ("Gearbox", "4-speed automatic"), ("Official fuel use", "16.4 L/100 km · Japanese 10-mode cycle")],
  lab=[("Number of rotors", "cyl", [("r3", "3"), ("r2", "2"), ("r4", "4")]), ("Forced induction", "turbo", [("biseq", "Seq. twin"), ("simple", "Single"), ("aucune", "None")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: 3-rotor rotary · one combustion every third of a turn · sequential twin-turbo · stock exhaust",
  note="3D view · Stock Mazda 20B-REW (Eunos Cosmo)", idle=(800, "800 rpm", 6500),
  why_title="Why it is one of a kind",
  why=[("Smoothness", "Smoother than a V8", "According to Mazda's engineers, a three-rotor's torque pulses are smaller than a V8's, and close to a V12's."),
       ("Torque", "402 N·m from 3,000 rpm", "Power is capped at 280 PS by the Japanese makers' agreement. Torque, though, is 37% higher than the 13B in the same car."),
       ("Production", "The only one ever sold", "No other maker has sold a three-rotor car. Mazda never built another one.")],
  gripes=[("Thirsty", "16.4 L/100 km officially. During its 1990 test, Best Car measured 40 L/100 km. A long-term owner talks of 14 to 25 L/100 km instead."),
          ("Too much torque for the car", "The wheels spun at the start in Best Car's test, and the chassis lacked ability according to the journalist. The gearbox was a 4-speed automatic, with no other choice."),
          ("Very expensive", "5.3 million yen for the top version in 1990, against 4.45 million for a Skyline GT-R."),
          ("An owner's life", "An owner interviewed by Best Car, 182,000 km in 21 years: engine rebuilt after water leaked into the chambers, blow-off valve broken twice, many parts no longer made. That is one car, not a statistic."),
          ("A recall", "In 1999 all 8,853 Cosmos were recalled in Japan: an air-conditioning relay could burn and, at worst, catch fire.")],
  timeline=[("1986", "Mazda's first three-rotor races at Le Mans in the 757. Mazda calls it 13G at the time."),
            ("1987", "The 757 finishes 7th at the Le Mans 24 Hours, then the best result for a Japanese car."),
            ("1990", "The Eunos Cosmo comes out in April, with the 20B-REW or the 13B-REW, and the first factory-fitted GPS."),
            ("1991", "In February, Mazda presents its sequential twin-turbo system to SAE engineers."),
            ("1995", "Production ends in August. The last cars are sold in June 1996."),
            ("1999", "All Cosmos are recalled in Japan for an air-conditioning relay: 8,853 cars, both engines included.")],
  sources=[(MZ, "Mazda — the Cosmo"), (M100, "Mazda — 100 years, the Eunos Cosmo"), (M2M, "Mazda — 2 million rotaries (2023)"), (MRE, "Mazda — racing rotaries"), (MLM, "Mazda — Le Mans results"), (MEP, "Mazda — Le Mans stories"),
           (MTR, "Mazda — 2003 technical review (Japanese)"), (PAT, "Mazda — two-piece shaft patent"), (MLIT, "Japanese Transport Ministry — 1999 recall (Japanese)"), (CS, "Carsensor — 20B data (Japanese)"), (GX, "Goo-net — 20B data"),
           (BC1, "Best Car — the Eunos Cosmo (Japanese)"), (BC4, "Best Car — the 1990 test (Japanese)"), (BCOV, "Best Car — an owner (Japanese)"), (OPT, "Option — the Cosmo's technology (Japanese)"), (PIO, "Pioneer — 1990 chronology"), (JNC, "Japanese Nostalgic Car — the Cosmo's GPS"), (AS, "AutoSpeed — 2002 road test" + AA)],
  facts=[("A shaft cut in two", "The shaft's three eccentric lobes are 120° apart. A one-piece shaft cannot pass through the middle rotor's gear, so Mazda made it in two pieces joined by a taper.", PAT, "Mazda — the patent"),
         ("The 13B's parts", "The rotors and their housings are the same as the 13B's. Mazda simply adds a third: 3 × 654 cc.", MRE, "Mazda — racing rotaries"),
         ("Born at Le Mans", "The three-rotor raced before it reached the road, in the 1986 Mazda 757.", MLM, "Mazda — Le Mans results"),
         ("Known by ear", "In 1986 the Le Mans timekeepers picked out the 757 by its exhaust sound, unlike any other.", MEP, "Mazda — Le Mans stories"),
         ("The first factory GPS", "April 1990: the Cosmo has a factory-fitted GPS, made by Mitsubishi Electric. Pioneer's first add-on GPS arrived two months later.", PIO, "Pioneer — 1990 chronology"),
         ("Lost in the Pacific", "There were few satellites in 1990. Best Car tells of a Cosmo shown in the middle of the ocean while it was driving on the expressway.", BC1, "Best Car — the Eunos Cosmo (Japanese)"),
         ("A touch screen in 1990", "GPS, radio and air conditioning were controlled on a touch screen, the ancestor of today's according to Best Car.", BC1, "Best Car — the Eunos Cosmo (Japanese)"),
         ("Two turbos of different sizes", "According to Option, the first Hitachi turbo is made to respond fast, the second for flow. The second is already spinning a little before it comes in, for a smooth hand-over.", OPT, "Option — the Cosmo's technology (Japanese)"),
         ("Second turbo at about 4,000 rpm", "That is what AutoSpeed measured in 2002, with about 0.6 bar of maximum boost. Mazda has not published these figures.", AS, "AutoSpeed — 2002 road test" + AA),
         ("A Le Mans tribute... with four rotors", "In 1991 the Cosmo Type SX celebrated the 787B's Le Mans win. But the 787B had a four-rotor engine, the R26B, not the 20B.", MRE, "Mazda — racing rotaries")],
  papers_lead="Three Mazda papers on this engine or its technology, and one on its racing big brother. Mazda's technical review is free.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Three rotors, three combustions per shaft turn, one every third of a turn: as many as a six-cylinder at the same revs, but with no valves at all.",
         "admission": "Two turbos and an intercooler: what you mostly hear is the air being drawn in and the turbos blowing.",
         "distribution": "",
         "turbos": "One turbo first, then the second joins it at about 4,000 rpm according to AutoSpeed. The hand-over is almost seamless.",
         "echappement": "Three housings, three exhaust outlets. At Le Mans, this sound is how people recognised the Mazda."}),
}

PARTS = {
"fr": dict(seen={
    "rotor": "trois rotors, les mêmes que ceux du 13B. Un de plus que sur une RX-7.",
    "arbre-excentrique": "en deux parties, emboîtées par un cône : d'une seule pièce, il ne passerait pas à travers le rotor du milieu.",
    "turbo": "deux turbos Hitachi : un seul à bas régime, les deux en haut."},
  terms=[("Rotatif (Wankel)", "Rayon générateur et excentricité", "Les deux cotes qui dessinent un moteur rotatif : la taille du rotor et le décalage de son centre. Sur le 13B et le 20B : 105 mm et 15 mm."),
    ("L/100 km et mpg", "Cycle japonais 10 modes et 10-15", "Les parcours d'essai officiels au Japon. Le 10 modes, plus ancien, ne simule que la ville. Le 10-15 ajoute une partie plus rapide : ses chiffres ne se comparent pas à ceux du 10 modes.")]),
"en": dict(seen={
    "rotor": "three rotors, the same as the 13B's. One more than in an RX-7.",
    "eccentric-shaft": "in two pieces joined by a taper: in one piece, it would not pass through the middle rotor.",
    "turbo": "two Hitachi turbos: just one at low revs, both higher up."},
  terms=[("Rotary (Wankel)", "Generating radius and eccentricity", "The two dimensions that define a rotary engine: the size of the rotor and the offset of its centre. On the 13B and 20B: 105 mm and 15 mm."),
    ("L/100 km and mpg", "Japanese 10-mode and 10-15 cycles", "Japan's official test drives. The older 10-mode only simulates town driving. The 10-15 adds a faster part, so its figures cannot be compared with 10-mode ones.")]),
}
