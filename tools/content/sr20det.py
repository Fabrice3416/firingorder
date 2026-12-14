# Nissan SR20DET (Silvia). Facts checked 14 Dec 2026 (Nissan releases, archived S15 catalogue, S14 service manual, SAE, recall register; no Wikipedia).
# Firing order 1-3-4-2 and idle 800 rpm are official (S14 service manual).
# Not shown because unsourced: redline (the dial's red zone is approximate), boost pressure, engine weight, 2001 GT300 title.
# Traps: S13 fuel figure is on the older 10-mode cycle. Nissan gives a date for the end, not a reason. GTI-R is the only one with four throttles.
TEMPLATE, SLUG = "4g63", "sr20det"
FORBIDDEN = ["Mitsubishi", "4G63", "Lancer", "Mäkinen", "MIVEC", "4g63.html", 'data-mod="als"', "Silent Shaft"]
W = "https://web.archive.org/web/"
S15EN = "https://global.nissannews.com/en/releases/19990119-e_presskit"
S15JA = "https://global.nissannews.com/ja-JP/releases/print/nissan-releases-all-new-silvia-j"
S15SPEC = W + "20010207214657/http://www.nissan.co.jp:80/SILVIA/9901/syogen.html"
S15MEC = W + "20010907134131/http://www.nissan.co.jp:80/SILVIA/S15/0105/MECHANISM/contents01.html"
END = "https://global.nissannews.com/ja-JP/releases/020124-03"
XT = "https://global.nissannews.com/ja-JP/releases/010206-01"
HC = "https://www.nissan-global.com/EN/HERITAGE_COLLECTION/"
H13, H14, HGTI, HWRC, HPRI = HC + "silvia_ks.html", HC + "silvia_ks_s14.html", HC + "Pulsar_GTI-R.html", HC + "short_story/en_p19-01.html", HC + "Primera_GT.html"
NIS5 = "https://www.nismo.co.jp/nismo_history/other_activities/vol_05/"
NIS270 = "https://www.nismo.co.jp/nismo_history/complete_car/vol_01/"
FSM = "https://sr20tuning.net/wp-content/uploads/2016/08/s14_zenki_sr20det_english_text.pdf"
MF13 = "https://car.motor-fan.jp/catalog/model/silvia/grade/1502068"
MF14 = "https://car.motor-fan.jp/catalog/model/silvia/grade/1502045"
JC = "https://www.jcoty.org/record/coty1988/"
BC = "https://bestcarweb.jp/feature/column/525914"
MIQ = "https://motoiq.com/5-performance-car-engines-that-suck/4/"
MIQ3 = "https://motoiq.com/the-full-bolt-on-sr20-engine-part-one-the-basics/6/"
HPA = "https://www.hpacademy.com/technical-articles/everything-about-the-sr20det/"
MT = "https://www.motortrend.com/how-to/1808-the-sr20det"
AE_ = "https://www.autoexpress.co.uk/nissan/104944/nissan-200sxsilvia-s14-buying-guide-and-review-1995-2000"
MS = "https://www.motorsportmagazine.com/archive/article/november-1994/59/road-test/"
EVO = "https://www.evo.co.uk/nissan/207735/used-nissan-sunny-gti-r-1990-1994-review-and-specs-of-the-unknown-rally-special"
AS97 = "https://www.as-web.jp/supergt/1371409/2"
SH = "https://automayt.github.io/speedhunters-archive/2023/07/the-perfect-nissan-silvia-nob-taniguchis-iconic-s15/"
JNC = "https://japanesenostalgiccar.com/nissan-sr20-engines-mercury-ep/"
KA = "https://doi.org/10.4271/890776"
SAE = "https://doi.org/10.4271/901714"
PAPERS = [(SAE, "Development of Four Cylinder SR Engine", "A. Sobue, T. Kawamura, T. Ninomiya (Nissan) · SAE 901714, 1990",
           "Le moteur présenté par ses ingénieurs : tout en aluminium, avec un son travaillé. Payant, résumé gratuit.", "The engine presented by its engineers: all aluminium, with a sound they worked on. Paywalled, free abstract."),
          ("https://doi.org/10.4271/900125", "Development of a Ball Bearing Turbocharger", "M. Aida, T. Umaoka, T. Mitsui, Y. Ushijima (Nissan) · SAE 900125, 1990",
           "Nissan travaillait déjà sur le turbo à roulements à billes. Étude générale, pas sur le SR20DET. Payant.", "Nissan was already working on ball-bearing turbos. A general study, not about the SR20DET. Paywalled."),
          ("https://dcsl.gatech.edu/papers/cep10.pdf", "Steady-state drifting stabilization of RWD vehicles", "E. Velenis, D. Katzourakis, E. Frazzoli, P. Tsiotras, R. Happee · Control Engineering Practice 19(11), 2011",
           "Comment une propulsion tient en drift, d'après la conduite d'un pilote expert. Gratuit.", "How a rear-drive car holds a drift, based on an expert driver. Free."),
          ("https://doi.org/10.1115/1.4027471", "A Controller Framework for Autonomous Drifting", "R. Hindiyeh, J. C. Gerdes (Stanford) · J. Dynamic Systems, Measurement, and Control 136(5), 2014",
           "Une voiture qui drifte toute seule, essayée pour de vrai. Payant.", "A car that drifts by itself, tested for real. Paywalled.")]
AC, AA = " (copie archivée)", " (archived copy)"

C = {
"fr": dict(
  engine="sr20det", maker="Nissan", name="SR20DET", num="18", years="Nissan · 1991 – 2002 (Silvia)", title="Nissan SR20DET (Silvia)",
  desc="Le SR20DET des Nissan Silvia S13, S14 et S15 éclaté pièce par pièce : 2 litres turbo, tout en aluminium, de 205 à 250 ch. Ses forces, ses défauts et son mode drift à écouter.",
  sub="4 cylindres en ligne · 2,0 L · turbo · tout aluminium",
  intro="Le 4 cylindres turbo des Silvia S13, S14 et S15, le moteur qu'on associe au drift. Un bloc léger en aluminium, un turbo, et les roues motrices à l'arrière. Les Américains ne l'ont jamais eu dans leur version de la voiture, alors ils l'ont importé et monté eux-mêmes. Essayez le mode Drift, à côté du compte-tours.",
  spec_title="250 ch · Silvia S15 spec-R 1999 (Japon)",
  specs=[("Architecture", "4 en ligne, 16 s."), ("Cylindrée", "1 998 cm³"), ("Alésage × course", "86 × 86 mm"), ("Compression", "8,5 : 1"), ("Puissance", "250 ch à 6 400 tr/min"),
         ("Couple", "275 N·m à 4 800 tr/min"), ("Ralenti (S14)", "800 tr/min"), ("Ordre d'allumage", "1-3-4-2"), ("Consommation officielle", "8,9 L/100 km · cycle japonais 10-15")],
  lab=[("Nombre de cylindres", "cyl", [("4", "4"), ("6", "6")]), ("Suralimentation", "turbo", [("moyen", "Turbo"), ("simple", "Plus gros turbo"), ("aucune", "Aucune")]),
       ("Papillons", "itb", [("off", "Un seul"), ("on", "Quatre (GTI-R)")]), ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 4 en ligne · ordre d'allumage 1-3-4-2 · turbo · échappement d'origine",
  note="Vue isométrique · Nissan SR20DET d'origine (Silvia S15)", idle=(800, "800 tr/min", 6900),
  why_title="Pourquoi les drifteurs l'adorent",
  why=[("La recette", "Petit moteur, roues arrière motrices", "Un petit moteur en aluminium, une boîte manuelle, les roues arrière motrices et 1 240 kg pour la S15. Tout ce qu'il faut pour faire glisser l'arrière."),
       ("Le couple", "275 N·m, toujours", "De la S13 à la S15, la puissance passe de 205 à 250 ch, mais le couple officiel ne bouge pas. La poussée reste la même, c'est en haut des tours que la voiture gagne."),
       ("Le swap", "Un moteur qui voyage", "La 240SX américaine est la même voiture avec un autre moteur. Un SR20DET complet venu du Japon s'y monte assez facilement, et la mode est partie avec le drift, au début des années 2000.")],
  gripes=[("Des culbuteurs qui sautent", "Chaque came pousse une pièce en Y qui ouvre deux soupapes. Rien ne la tient vraiment en place : un surrégime suffit pour qu'elle saute, disent MotoIQ et HP Academy. Elle peut alors abîmer tout le moteur."),
          ("Les coussinets de bielle manquent d'huile", "MotoIQ critique un graissage trop faible et une petite réserve d'huile. Cela concerne surtout une conduite sur circuit."),
          ("Des arbres à cames qui s'usent", "Auto Express et HP Academy préviennent : ils reçoivent peu d'huile, donc il ne faut jamais sauter une vidange."),
          ("Un échangeur ridicule", "MotoIQ parle du plus petit intercooler qu'ils aient jamais vu. Sur la Pulsar de rallye, celui posé au-dessus du moteur chauffait tellement qu'on le surnommait « l'interréchauffeur »."),
          ("Rugueux en haut", "Au-dessus de 5 000 tr/min, on sent que c'est un 4 cylindres, écrivait Motor Sport en 1994."),
          ("Presque plus de voitures d'origine", "Beaucoup ont été modifiées. Au Royaume-Uni, Auto Express juge les S14 intactes et en bon état « exceptionnellement rares ».")],
  timeline=[("1989", "Le SR20DET apparaît en octobre dans une berline familiale, la Bluebird, avec quatre roues motrices et 205 ch."),
            ("1990", "La Pulsar GTI-R de 230 ch arrive en août, pour aller en rallye."),
            ("1991", "En janvier, la Silvia S13 abandonne son 1,8 litre et reçoit le SR20DET."),
            ("1992", "Stig Blomqvist finit 3e en Suède, seul podium mondial de la Pulsar GTI-R. Nissan quitte le championnat du monde à la fin de l'année."),
            ("1993", "La Silvia S14 sort en octobre avec 220 ch et un calage variable à l'admission."),
            ("1997", "Une Silvia S14 gagne le championnat japonais JGTC dans la classe GT300."),
            ("1999", "La Silvia S15 est lancée le 19 janvier : 250 ch et une boîte à 6 rapports."),
            ("2001", "Nobuteru Taniguchi gagne le premier championnat de drift D1 Grand Prix avec sa S15."),
            ("2002", "La production de la Silvia s'arrête en août, quand de nouvelles règles antipollution s'appliquent au Japon.")],
  sources=[(S15EN, "Nissan — lancement de la S15 (1999)"), (S15SPEC, "Nissan — fiche technique de la S15, japonais" + AC), (S15MEC, "Nissan — le moteur de la S15, japonais" + AC), (H13, "Nissan — la Silvia S13"), (H14, "Nissan — la Silvia S14"), (HGTI, "Nissan — la Pulsar GTI-R"), (HWRC, "Nissan — les résultats en rallye"), (NIS5, "NISMO — les voitures de rallye (japonais)"),
           (END, "Nissan — l'arrêt de la Silvia, 2002 (japonais)"), (FSM, "Nissan — manuel d'atelier S14 (copie, 22 Mo)"), (MF13, "Motor-Fan — catalogue S13 (japonais)"), (MF14, "Motor-Fan — catalogue S14 (japonais)"), (BC, "Best Car — les règles de 2002 (japonais)"), (MIQ, "MotoIQ — les points faibles"), (MIQ3, "MotoIQ — l'intercooler"), (HPA, "HP Academy — tout sur le SR20DET"),
           (MT, "MotorTrend — le SR20DET"), (AE_, "Auto Express — guide d'achat S14"), (MS, "Motor Sport — essai de 1994"), (EVO, "evo — la Sunny GTI-R"), (AS97, "autosport web — le titre de 1997 (japonais)"), (SH, "Speedhunters — la S15 de Taniguchi")],
  facts=[("Son nom est une fiche technique", "SR est la famille du moteur, 20 veut dire 2,0 litres, D deux arbres à cames, E injection électronique et T turbo.", MT, "MotorTrend — le SR20DET"),
         ("Pourquoi l'Amérique ne l'a pas eu", "Nissan a créé un autre moteur, un 2,4 litres sans turbo, « exclusivement » pour l'Amérique du Nord. Il était fait pour être souple en conduite de tous les jours.", KA, "Nissan — article SAE de 1989"),
         ("Roi, dame, valet", "Les versions de la S13 s'appellent K's, Q's et J's, comme les cartes King, Queen et Jack. Le turbo, c'est le roi.", H13, "Nissan — la Silvia S13"),
         ("La Silvia a failli avoir un V6", "Nissan y a pensé pour la S14, puis a gardé le 4 cylindres turbo, plus léger et plus facile à loger.", MS, "Motor Sport — essai de 1994"),
         ("Rouge, puis noir", "On reconnaît les premiers SR20DET à leur couvre-culasse rouge. Les suivants sont noirs, mais presque rien n'a changé à l'intérieur.", HPA, "HP Academy — tout sur le SR20DET"),
         ("Quatre papillons, comme la Skyline GT-R", "La Pulsar GTI-R a un papillon par cylindre. C'est la seule version du SR20DET à en avoir quatre. Essayez l'option plus haut.", NIS5, "NISMO — les voitures de rallye (japonais)"),
         ("Le plus puissant est dans un SUV", "En 2001, le Nissan X-Trail GT reçoit un cousin du SR20DET, le SR20VET, avec 280 ch. Plus que toutes les Silvia de série.", XT, "Nissan — le X-Trail GT (japonais)"),
         ("Champion sans turbo", "Un cousin sans turbo, le SR20DE, a gagné le championnat britannique BTCC 1999 dans la Primera : plus de 300 ch à 8 300 tr/min.", HPRI, "Nissan — la Primera GT"),
         ("Voiture de l'année, avec l'ancien moteur", "La S13 a été élue voiture de l'année au Japon en 1988, deux ans avant de recevoir le SR20DET.", JC, "Car of the Year Japan — 1988-1989"),
         ("Des moteurs neufs vingt ans après", "En 2022, un concessionnaire de Tokyo a annoncé 30 SR20DET neufs, avec l'accord de Nissan.", JNC, "Japanese Nostalgic Car — les SR20 neufs")],
  papers_lead="Deux articles de Nissan, puis deux études scientifiques sur le drift. La première des deux est gratuite.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Quatre combustions tous les deux tours, une par demi-tour. Le son est sec et râpeux, surtout au-dessus de 5 000 tr/min.",
         "admission": "Un seul papillon. Essayez les quatre papillons de la Pulsar GTI-R : l'aspiration devient plus forte et plus nette.",
         "distribution": "Deux arbres à cames entraînés par chaîne et 16 soupapes, ouvertes deux par deux par des culbuteurs en Y.",
         "turbos": "Un seul turbo. Lâchez l'accélérateur à haut régime : on l'entend souffler.",
         "echappement": "Nissan a travaillé le son de l'échappement sur les S15 à boîte manuelle. En mode Drift, les coups d'embrayage relancent le moteur."}),
"en": dict(
  engine="sr20det", maker="Nissan", name="SR20DET", num="18", years="Nissan · 1991 – 2002 (Silvia)", title="Nissan SR20DET (Silvia)",
  desc="The SR20DET of the Nissan Silvia S13, S14 and S15 exploded piece by piece: a 2-liter all-aluminium turbo engine, from 205 to 250 PS. Its strengths, its faults and a drift mode to listen to.",
  sub="Inline-4 · 2.0 L · turbo · all aluminium",
  intro="The turbo four-cylinder of the Silvia S13, S14 and S15, the engine people link with drifting. A light aluminium block, a turbo, and drive to the rear wheels. Americans never got it in their version of the car, so they imported it and fitted it themselves. Try the Drift mode, next to the rev counter.",
  spec_title="250 PS · 1999 Silvia S15 spec-R (Japan)",
  specs=[("Layout", "Inline-4, 16 v."), ("Displacement", "1,998 cc"), ("Bore × stroke", "86 × 86 mm"), ("Compression", "8.5 : 1"), ("Power", "250 PS (247 hp) at 6,400 rpm"),
         ("Torque", "275 N·m at 4,800 rpm"), ("Idle (S14)", "800 rpm"), ("Firing order", "1-3-4-2"), ("Official fuel use", "8.9 L/100 km · Japanese 10-15 cycle")],
  lab=[("Number of cylinders", "cyl", [("4", "4"), ("6", "6")]), ("Forced induction", "turbo", [("moyen", "Turbo"), ("simple", "Bigger turbo"), ("aucune", "None")]),
       ("Throttles", "itb", [("off", "Just one"), ("on", "Four (GTI-R)")]), ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: inline-4 · firing order 1-3-4-2 · turbo · stock exhaust",
  note="Isometric view · Stock Nissan SR20DET (Silvia S15)", idle=(800, "800 rpm", 6900),
  why_title="Why drifters love it",
  why=[("The recipe", "Small engine, driven rear wheels", "A small aluminium engine, a manual gearbox, rear-wheel drive and 1,240 kg for the S15. Everything you need to make the back slide."),
       ("Torque", "275 N·m, always", "From the S13 to the S15, power goes from 205 to 250 PS, but official torque never moves. The push stays the same; the car gains at the top of the rev range."),
       ("The swap", "An engine that travels", "The American 240SX is the same car with a different engine. A complete SR20DET from Japan fits fairly easily, and the fashion took off with drifting in the early 2000s.")],
  gripes=[("Rocker arms that jump out", "Each cam pushes a Y-shaped part that opens two valves. Nothing really holds it in place: one over-rev is enough to throw it, say MotoIQ and HP Academy. It can then wreck the whole engine."),
          ("Rod bearings short of oil", "MotoIQ criticizes weak oiling and a small oil supply. This is mostly a concern for track driving."),
          ("Camshafts that wear", "Auto Express and HP Academy warn that they get little oil, so never skip an oil change."),
          ("A joke of an intercooler", "MotoIQ calls it perhaps the smallest they have ever seen. On the rally Pulsar, the one above the engine got so hot it was nicknamed the \"interwarmer\"."),
          ("Rough at the top", "Above 5,000 rpm you can tell it is a four-cylinder, Motor Sport wrote in 1994."),
          ("Hardly any original cars left", "Many have been modified. In the UK, Auto Express calls untouched S14s in good condition \"exceptionally rare\".")],
  timeline=[("1989", "The SR20DET appears in October in a family sedan, the Bluebird, with four-wheel drive and 205 PS."),
            ("1990", "The 230 PS Pulsar GTI-R arrives in August, built to go rallying."),
            ("1991", "In January, the Silvia S13 drops its 1.8-liter and gets the SR20DET."),
            ("1992", "Stig Blomqvist finishes 3rd in Sweden, the Pulsar GTI-R's only world championship podium. Nissan leaves the series at the end of the year."),
            ("1993", "The Silvia S14 comes out in October with 220 PS and variable intake timing."),
            ("1997", "A Silvia S14 wins the GT300 class of Japan's JGTC championship."),
            ("1999", "The Silvia S15 is launched on January 19: 250 PS and a 6-speed gearbox."),
            ("2001", "Nobuteru Taniguchi wins the first D1 Grand Prix drifting championship in his S15."),
            ("2002", "Silvia production ends in August, as new emission rules take effect in Japan.")],
  sources=[(S15EN, "Nissan — S15 launch (1999)"), (S15SPEC, "Nissan — S15 specifications, Japanese" + AA), (S15MEC, "Nissan — the S15's engine, Japanese" + AA), (H13, "Nissan — the Silvia S13"), (H14, "Nissan — the Silvia S14"), (HGTI, "Nissan — the Pulsar GTI-R"), (HWRC, "Nissan — rally results"), (NIS5, "NISMO — the rally cars (Japanese)"),
           (END, "Nissan — the end of the Silvia, 2002 (Japanese)"), (FSM, "Nissan — S14 service manual (copy, 22 MB)"), (MF13, "Motor-Fan — S13 catalogue (Japanese)"), (MF14, "Motor-Fan — S14 catalogue (Japanese)"), (BC, "Best Car — the 2002 rules (Japanese)"), (MIQ, "MotoIQ — weak points"), (MIQ3, "MotoIQ — the intercooler"), (HPA, "HP Academy — everything about the SR20DET"),
           (MT, "MotorTrend — the SR20DET"), (AE_, "Auto Express — S14 buying guide"), (MS, "Motor Sport — 1994 road test"), (EVO, "evo — the Sunny GTI-R"), (AS97, "autosport web — the 1997 title (Japanese)"), (SH, "Speedhunters — Taniguchi's S15")],
  facts=[("Its name is a spec sheet", "SR is the engine family, 20 means 2.0 liters, D twin camshafts, E electronic injection and T turbo.", MT, "MotorTrend — the SR20DET"),
         ("Why America never got it", "Nissan developed another engine, a 2.4-liter with no turbo, \"exclusively\" for North America. It was made to be flexible in everyday driving.", KA, "Nissan — 1989 SAE paper"),
         ("King, Queen, Jack", "The S13 versions are called K's, Q's and J's, after the playing cards. The turbo is the King.", H13, "Nissan — the Silvia S13"),
         ("The Silvia nearly got a V6", "Nissan considered one for the S14, then kept the turbo four, which was lighter and easier to fit.", MS, "Motor Sport — 1994 road test"),
         ("Red, then black", "Early SR20DETs are known by their red rocker cover. Later ones are black, but almost nothing changed inside.", HPA, "HP Academy — everything about the SR20DET"),
         ("Four throttles, like the Skyline GT-R", "The Pulsar GTI-R has one throttle per cylinder. It is the only SR20DET with four. Try the option above.", NIS5, "NISMO — the rally cars (Japanese)"),
         ("The most powerful one is in an SUV", "In 2001 the Nissan X-Trail GT got a cousin of the SR20DET, the SR20VET, with 280 PS. More than any production Silvia.", XT, "Nissan — the X-Trail GT (Japanese)"),
         ("Champion without a turbo", "A non-turbo cousin, the SR20DE, won the 1999 British BTCC championship in the Primera: more than 300 PS at 8,300 rpm.", HPRI, "Nissan — the Primera GT"),
         ("Car of the year, with the old engine", "The S13 was voted Japan's car of the year in 1988, two years before it got the SR20DET.", JC, "Car of the Year Japan — 1988-1989"),
         ("New engines twenty years later", "In 2022 a Tokyo dealer announced 30 brand-new SR20DETs, with Nissan's agreement.", JNC, "Japanese Nostalgic Car — the new SR20s")],
  papers_lead="Two papers by Nissan, then two scientific studies of drifting. The first of those two is free.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Four combustions every two turns, one per half turn. The sound is dry and raspy, especially above 5,000 rpm.",
         "admission": "A single throttle. Try the Pulsar GTI-R's four throttles: the intake gets louder and sharper.",
         "distribution": "Two chain-driven camshafts, and 16 valves opened in pairs by Y-shaped rocker arms.",
         "turbos": "A single turbo. Lift off at high revs and you hear it breathe out.",
         "echappement": "Nissan worked on the exhaust sound of manual S15s. In Drift mode, clutch kicks throw the revs back up."}),
}

PARTS = {
"fr": dict(seen={
    "bloc": "en aluminium, pour alléger l'avant de la voiture.",
    "soupapes": "des culbuteurs en Y ouvrent les soupapes deux par deux. Ils peuvent sauter en cas de surrégime.",
    "papillons-individuels": "un seul papillon sur la Silvia, mais quatre sur la Pulsar GTI-R.",
    "intercooler": "très petit d'origine, l'un des plus petits jamais vus selon MotoIQ."},
  terms=[("Swap", "Drift", "Faire glisser l'arrière de la voiture volontairement, et tenir la glissade d'un virage à l'autre. C'est né au Japon, et c'est devenu un sport."),
    ("Drift", "Coup d'embrayage (clutch kick)", "Débrayer puis relâcher d'un coup, pied au plancher. Le moteur monte dans les tours et fait patiner les roues arrière : la glissade est lancée."),
    ("Rupteur", "Surrégime", "Faire tourner le moteur plus vite que prévu, par exemple en rétrogradant trop tôt. Le rupteur n'y peut rien, car ce sont les roues qui entraînent le moteur."),
    ("Turbo à double entrée (twin scroll)", "Turbo sur roulements à billes", "L'axe du turbo tourne sur des billes au lieu de bagues lisses. Moins de frottement, donc le turbo se lance plus vite.")]),
"en": dict(seen={
    "block": "in aluminium, to lighten the front of the car.",
    "valves": "Y-shaped rocker arms open the valves in pairs. They can jump out if the engine is over-revved.",
    "individual-throttles": "just one throttle on the Silvia, but four on the Pulsar GTI-R.",
    "intercooler": "very small as standard, one of the smallest ever seen according to MotoIQ."},
  terms=[("Engine swap", "Drifting", "Making the rear of the car slide on purpose, and holding the slide from one corner to the next. It was born in Japan and became a sport."),
    ("Drifting", "Clutch kick", "Pressing the clutch then dropping it, foot to the floor. The revs jump and the rear wheels spin: the slide has started."),
    ("Rev limiter", "Over-rev", "Spinning the engine faster than it was designed for, for example by changing down too early. The rev limiter can't help, because the wheels are driving the engine."),
    ("Twin-scroll turbo", "Ball-bearing turbo", "The turbo's shaft runs on balls instead of plain bushings. Less friction, so the turbo spins up faster.")]),
}
