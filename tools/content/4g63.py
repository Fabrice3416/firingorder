# Mitsubishi 4G63 turbo (Lancer Evolution). Facts checked 13 Dec 2026 (Mitsubishi press PDFs and manuals, FIA, NHTSA; no Wikipedia).
# Firing order 1-3-4-2 and idle 850 rpm are official (US Evo VIII service manual).
# Not shown because unsourced: balance-shaft belt failures, Saab/Fiat licences, EPA figures, engine weight, total WRC wins (25 or 28).
TEMPLATE, SLUG = "audi5", "4g63"
FORBIDDEN = ["Audi", "TFSI", "RS 3", "TT RS", "audi5.html", 'data-v="5"', "Quattro", "quattro"]
W = "https://web.archive.org/web/"
PI = W + "20050528162533/http://www.mitsubishi-motors.co.jp:80/EVO/pdf/PressInformation.pdf"
SPEC = W + "20060410091438/http://www.mitsubishi-motors.co.jp:80/evo/spec/spe_01.html"
PR = W + "2005/http://media.mitsubishi-motors.com/pressrelease/e/products/detail%s.html"
US06 = "https://media.mitsubishicars.com/en-US/releases/2006-lancer-evolution-press-kit"
US04 = "https://media.mitsubishicars.com/presskits/2004-mitsubishi-lancer-evolution-press-kit"
EV = "https://evoscan.com/wp-content/uploads/simple-file-list/Manuals/"
TIM = W + "20251108122015/" + EV + "Evo4-5/Tim/G_1.pdf"
WM = W + "20240706043634/" + EV + "Evo8/GR00003800-11A.pdf"
WMB = W + "20240705115820/" + EV + "Evo8/GR00002400-11B.pdf"
MUS = W + "2004/http://www.mitsubishi-motors.com/corporate/museum/motorsports/e/90s/%s.htm"
BC = "https://bestcarweb.jp/feature/column/397511"
BC280 = "https://bestcarweb.jp/feature/column/726988"
MFB = "https://motor-fan.jp/article/9618/"
HPA = "https://www.hpacademy.com/forum/general-engine-building-discussion/show/4g63-crank-walk/"
PH = "https://www.pistonheads.com/news/ph-buying-guides/mitsubishi-lancer-evo-ix--ph-used-buying-guide/49066"
PH4 = "https://www.pistonheads.com/news/general-pistonheads/mitsubishi-takes-fq-to-new-level/9364"
PK = "https://www.parkers.co.uk/mitsubishi/lancer-evo/evo-ix/review/mpg-running-costs"
EVO = "https://www.evo.co.uk/mitsubishi/6316/mitsubishi-evo"
GRM = "https://grassrootsmotorsports.com/articles/buyer-guide-2003-2006-mitsubishi-evo-viii-and-ix"
NHTSA = "https://api.nhtsa.gov/recalls/recallsByVehicle?make=mitsubishi&model=lancer%20evolution&modelYear=2005"
AIR = W + "20031006144847/http://www.mitsubishi-motors.com/corporate/environment/info/j/car/airtrek.html"
DZ = "https://www.dragzine.com/features/pri-2018-the-worlds-quickest-four-cylinder-doorslammer"
TIAL = "https://doi.org/10.2320/materia.39.193"
PAPERS = [(TIAL, "High-response TiAl Turbocharge for Passenger Vehicles", "T. Tetsui, M. Kyoya, T. Noda, T. Shibata, H. Hata (Mitsubishi Heavy Industries, Daido Steel) · Materia Japan 39(2), 2000 (japonais / Japanese)",
           "La turbine ultralégère montée sur la Lancer Evolution VI RS. En accès libre.", "The ultra-light turbine fitted to the Lancer Evolution VI RS. Free to read."),
          ("https://doi.org/10.1016/s0921-5093(01)01584-2", "Development of a TiAl turbocharger for passenger vehicles", "T. Tetsui · Materials Science and Engineering A 329-331, 2002",
           "La mise au point de cette turbine, en anglais.", "How that turbine was developed."),
          ("https://doi.org/10.4271/760111", "A Low Vibration Engine with Unique Counter-Balance Shafts", "H. Nakamura (Mitsubishi) · SAE 760111, 1976",
           "Le principe des arbres d'équilibrage Silent Shaft, expliqué par leur inventeur.", "The principle of the Silent Shaft balance shafts, explained by their inventor.")]
AC, AE = " (copie archivée)", " (archived copy)"

C = {
"fr": dict(
  engine="4g63", maker="Mitsubishi", name="4G63", num="16", years="Mitsubishi · 1987 – 2007 (turbo)", title="Mitsubishi 4G63 (Lancer Evolution)",
  desc="Le 4G63 turbo des Mitsubishi Lancer Evolution éclaté pièce par pièce : 280 ch, deux arbres d'équilibrage, un anti-lag de rallye et quatre titres mondiaux avec Tommi Mäkinen.",
  sub="4 cylindres en ligne · 2,0 L · turbo · arbres d'équilibrage",
  intro="Le 4 cylindres des Lancer Evolution, de la première à la neuvième. Un bloc en fonte de 2 litres, un gros turbo et deux arbres cachés dans le bloc pour calmer les vibrations. C'est avec lui que Tommi Mäkinen a gagné quatre titres mondiaux de rallye de suite, face à la Subaru Impreza et à son EJ20.",
  spec_title="280 ch · Lancer Evolution IX GSR 2005 (Japon)",
  specs=[("Architecture", "4 en ligne, 16 s."), ("Cylindrée", "1 997 cm³"), ("Alésage × course", "85 × 88 mm"), ("Compression", "8,8 : 1"), ("Puissance", "280 ch à 6 500 tr/min"),
         ("Couple", "400 N·m à 3 000 tr/min"), ("Zone rouge", "7 000 tr/min"), ("Coupure d'essence", "7 600 tr/min"), ("Ordre d'allumage", "1-3-4-2"), ("Consommation officielle", "10,0 L/100 km · cycle japonais 10-15")],
  lab=[("Nombre de cylindres", "cyl", [("4", "4"), ("6", "6")]), ("Suralimentation", "turbo", [("moyen", "Turbo"), ("simple", "Plus gros turbo"), ("aucune", "Aucune")]),
       ("Anti-lag", "als", [("off", "Coupé"), ("on", "Actif")]), ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 4 en ligne · ordre d'allumage 1-3-4-2 · turbo · échappement d'origine",
  note="Vue isométrique · Mitsubishi 4G63 d'origine (Evo IX)", idle=(850, "850 tr/min", 6900),
  why_title="Pourquoi il est devenu une légende",
  why=[("Le rallye", "Quatre titres de suite", "De 1996 à 1999, Tommi Mäkinen est champion du monde des rallyes chaque année avec ce moteur. En 1998, Mitsubishi gagne aussi le titre des marques, le seul de son histoire."),
       ("Le couple", "400 N·m avec 2 litres", "De la première à la neuvième version, la puissance officielle plafonne à 280 ch, mais le couple passe de 309 à 400 N·m. C'est lui qui fait décoller la voiture à la sortie des virages."),
       ("La douceur", "Deux arbres contre les vibrations", "Un 4 cylindres vibre par nature. Deux arbres lestés, les Silent Shaft, tournent en sens opposé dans le bloc pour annuler une grande partie de ces secousses.")],
  gripes=[("Le « crankwalk »", "La butée qui empêche le vilebrequin d'avancer ou de reculer peut s'user, et le moteur est perdu. Andre Simon, formateur chez HP Academy, vise les moteurs de l'Eclipse et des Evo I à IV, et dit n'avoir jamais vu de casse sur les suivants. Mitsubishi a bien changé cette pièce sur l'Evo V, sans parler de pannes."),
          ("Des révisions très rapprochées", "Au Royaume-Uni, un petit entretien tous les 7 000 km environ (4 500 miles) ou tous les six mois."),
          ("Deux courroies à surveiller", "Une pour les arbres à cames, une pour un arbre d'équilibrage. Selon le pays, la principale se change tous les 72 000 à 97 000 km environ."),
          ("Mou en bas", "Sous le régime où le turbo pousse, il manque de nerf. Grassroots Motorsports l'a noté sur l'Evo VIII."),
          ("Cher à nourrir", "Parkers a mesuré environ 17,7 L/100 km, et des pneus usés en moins de 8 000 km."),
          ("Un rappel aux États-Unis", "En 2005, des Evo ont été rappelées : un tuyau de refroidissement du turbo, mal fabriqué, pouvait fuir et prendre feu (rappel 05V-335).")],
  timeline=[("1987", "Le 4G63 à double arbre à cames et turbo arrive dans la Galant VR-4."),
            ("1992", "La première Lancer Evolution sort en octobre, avec 250 ch."),
            ("1995", "Première victoire mondiale d'une Lancer Evolution, au rallye de Suède."),
            ("1996", "Evo IV : le moteur est retourné dans la voiture et passe à 280 ch. Premier titre de Mäkinen."),
            ("1998", "Troisième titre de Mäkinen, et titre mondial des marques pour Mitsubishi."),
            ("1999", "L'Evo VI RS reçoit une turbine en titane-aluminium, une première sur une voiture de série selon Mitsubishi. Quatrième titre de Mäkinen."),
            ("2003", "L'Evo VIII est la première Evo vendue aux États-Unis."),
            ("2005", "Evo IX : le calage variable MIVEC arrive sur l'arbre à cames d'admission."),
            ("2007", "L'Evo X change de moteur. Le nouveau, en aluminium, pèse 12 kg de moins.")],
  sources=[(PI, "Mitsubishi — dossier de presse Evo IX, japonais" + AC), (SPEC, "Mitsubishi — fiche technique Evo IX" + AC), (PR % "1228", "Mitsubishi — lancement de l'Evo IX" + AC), (PR % "622", "Mitsubishi — lancement de l'Evo VI" + AC), (PR % "1682", "Mitsubishi — lancement de l'Evo X" + AC),
           (US06, "Mitsubishi — dossier américain 2006"), (US04, "Mitsubishi — dossier américain 2004"), (WM, "Mitsubishi — manuel d'atelier Evo VIII" + AC), (WMB, "Mitsubishi — manuel d'atelier, révision du moteur" + AC), (TIM, "Mitsubishi — manuel technique Evo IV et V" + AC),
           (MUS % "evo2", "Mitsubishi — musée du sport, Evo II" + AC), (MUS % "evo5", "Mitsubishi — musée du sport, Evo V" + AC), (MUS % "evo6", "Mitsubishi — musée du sport, Evo VI" + AC), (NHTSA, "NHTSA — registre des rappels"), (HPA, "HP Academy — le crankwalk"),
           (PH, "PistonHeads — guide d'achat Evo IX"), (PK, "Parkers — coûts d'utilisation"), (GRM, "Grassroots Motorsports — guide d'achat")],
  facts=[("L'anti-lag, même sur la route", "Le manuel des Evo IV et V décrit un système venu du rallye. Après une pleine accélération, il souffle de l'air dans le collecteur quand on lève le pied, pour que le turbo continue de tourner. Activez l'anti-lag plus haut pour entendre la version de course.", TIM, "Mitsubishi — manuel technique Evo IV et V" + AC),
         ("Porsche a acheté l'idée", "Les arbres d'équilibrage Silent Shaft ont été utilisés sous licence par Porsche, Volvo et Chrysler, selon Motor-Fan.", MFB, "Motor-Fan — les arbres d'équilibrage (japonais)"),
         ("À des hauteurs différentes", "L'astuce de Mitsubishi : les deux arbres ne sont pas au même niveau dans le bloc. Cela calme aussi le mouvement de bascule du moteur.", MFB, "Motor-Fan — les arbres d'équilibrage (japonais)"),
         ("Une turbine deux fois plus légère", "Le titane-aluminium est environ deux fois moins dense que le métal habituel des turbines. Le turbo se lance donc plus vite.", TIAL, "Mitsubishi Heavy Industries — article de 2000 (japonais)"),
         ("Bloqué à 280 ch", "Les marques japonaises s'étaient entendues pour ne pas annoncer plus de 280 ch, de 1989 à 2004.", BC280, "Best Car — la limite des 280 ch (japonais)"),
         ("Plus de 300 ch en vrai", "Mitsubishi Royaume-Uni a constaté que l'Evo IX dépassait les 300 ch. Elle y a été vendue sous le nom de FQ-300.", EVO, "Evo — la Lancer Evo IX"),
         ("405 ch en concession", "La FQ-400 britannique tirait 405 ch de ses 2 litres, soit plus de 200 ch par litre.", PH4, "PistonHeads — la FQ-400"),
         ("Le même moteur dans un SUV", "Mitsubishi a aussi monté le 4G63 turbo dans l'Airtrek, un SUV familial, avec 240 ch.", AIR, "Mitsubishi — fiche de l'Airtrek (japonais)" + AC),
         ("2 000 ch en dragster", "Une Eclipse préparée, dont le moteur vient du 4G63, a couvert le quart de mile en 6,20 s en 2018. C'était alors un record pour un 4 cylindres.", DZ, "Dragzine — le record de 2018")],
  papers_lead="Deux articles sur la turbine de l'Evo VI, un sur les arbres d'équilibrage. Titres en anglais.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Quatre combustions tous les deux tours, une par demi-tour : un son râpeux et nerveux, plus sec que celui d'un boxer.",
         "admission": "Un seul papillon. On entend surtout le turbo aspirer.",
         "distribution": "Deux arbres à cames entraînés par courroie et 16 soupapes à rattrapage de jeu hydraulique.",
         "turbos": "Un seul turbo à double entrée : il garde séparés les gaz des cylindres 1 et 4 et ceux des 2 et 3, pour se lancer plus vite.",
         "echappement": "Avec l'anti-lag actif, lâchez l'accélérateur au-dessus de 2 400 tr/min : l'échappement claque et le turbo continue de souffler."}),
"en": dict(
  engine="4g63", maker="Mitsubishi", name="4G63", num="16", years="Mitsubishi · 1987 – 2007 (turbo)", title="Mitsubishi 4G63 (Lancer Evolution)",
  desc="The Mitsubishi Lancer Evolution's turbo 4G63 exploded piece by piece: 280 PS, two balance shafts, rally anti-lag and four world titles with Tommi Mäkinen.",
  sub="Inline-4 · 2.0 L · turbo · balance shafts",
  intro="The four-cylinder of the Lancer Evolution, from the first to the ninth. A 2-liter cast-iron block, a big turbo, and two shafts hidden in the block to calm the vibrations. With it, Tommi Mäkinen won four world rally titles in a row, against the Subaru Impreza and its EJ20.",
  spec_title="280 PS · 2005 Lancer Evolution IX GSR (Japan)",
  specs=[("Layout", "Inline-4, 16 v."), ("Displacement", "1,997 cc"), ("Bore × stroke", "85 × 88 mm"), ("Compression", "8.8 : 1"), ("Power", "280 PS (276 hp) at 6,500 rpm"),
         ("Torque", "400 N·m at 3,000 rpm"), ("Redline", "7,000 rpm"), ("Fuel cut", "7,600 rpm"), ("Firing order", "1-3-4-2"), ("Official fuel use", "10.0 L/100 km · Japanese 10-15 cycle")],
  lab=[("Number of cylinders", "cyl", [("4", "4"), ("6", "6")]), ("Forced induction", "turbo", [("moyen", "Turbo"), ("simple", "Bigger turbo"), ("aucune", "None")]),
       ("Anti-lag", "als", [("off", "Off"), ("on", "On")]), ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: inline-4 · firing order 1-3-4-2 · turbo · stock exhaust",
  note="Isometric view · Stock Mitsubishi 4G63 (Evo IX)", idle=(850, "850 rpm", 6900),
  why_title="Why it became a legend",
  why=[("Rallying", "Four titles in a row", "From 1996 to 1999 Tommi Mäkinen was world rally champion every year with this engine. In 1998 Mitsubishi also won the manufacturers' title, the only one in its history."),
       ("Torque", "400 N·m from 2 liters", "From the first version to the ninth, official power stops at 280 PS, but torque goes from 309 to 400 N·m. That is what launches the car out of corners."),
       ("Smoothness", "Two shafts against vibration", "A four-cylinder shakes by nature. Two weighted shafts, the Silent Shafts, turn in opposite directions inside the block to cancel much of that shaking.")],
  gripes=[("\"Crankwalk\"", "The thrust bearing that stops the crankshaft moving back and forth can wear out, and the engine is lost. Andre Simon, a tutor at HP Academy, points to the engines of the Eclipse and the Evo I to IV, and says he never saw a failure on the later ones. Mitsubishi did change this part on the Evo V, without mentioning failures."),
          ("Very frequent servicing", "In the UK, a minor service every 4,500 miles or six months."),
          ("Two belts to watch", "One for the camshafts, one for a balance shaft. Depending on the country, the main one is changed every 45,000 to 60,000 miles."),
          ("Flat at low revs", "Below the speed where the turbo pushes, it lacks bite. Grassroots Motorsports noted it on the Evo VIII."),
          ("Expensive to feed", "Parkers saw just 16 mpg (UK), about 17.7 L/100 km, and tires worn out in under 5,000 miles."),
          ("A recall in the US", "In 2005 some Evos were recalled: a badly made turbo coolant hose could leak and catch fire (recall 05V-335).")],
  timeline=[("1987", "The twin-cam turbo 4G63 arrives in the Galant VR-4."),
            ("1992", "The first Lancer Evolution comes out in October, with 250 PS."),
            ("1995", "First world championship win for a Lancer Evolution, at the Swedish rally."),
            ("1996", "Evo IV: the engine is turned around in the car and goes to 280 PS. Mäkinen's first title."),
            ("1998", "Mäkinen's third title, and the manufacturers' world title for Mitsubishi."),
            ("1999", "The Evo VI RS gets a titanium-aluminide turbine, a first on a production car according to Mitsubishi. Mäkinen's fourth title."),
            ("2003", "The Evo VIII is the first Evo sold in the US."),
            ("2005", "Evo IX: MIVEC variable timing arrives on the intake camshaft."),
            ("2007", "The Evo X changes engine. The new one, in aluminium, weighs 12 kg less.")],
  sources=[(PI, "Mitsubishi — Evo IX press information, Japanese" + AE), (SPEC, "Mitsubishi — Evo IX specifications" + AE), (PR % "1228", "Mitsubishi — Evo IX launch" + AE), (PR % "622", "Mitsubishi — Evo VI launch" + AE), (PR % "1682", "Mitsubishi — Evo X launch" + AE),
           (US06, "Mitsubishi — 2006 US press kit"), (US04, "Mitsubishi — 2004 US press kit"), (WM, "Mitsubishi — Evo VIII service manual" + AE), (WMB, "Mitsubishi — service manual, engine overhaul" + AE), (TIM, "Mitsubishi — Evo IV and V technical manual" + AE),
           (MUS % "evo2", "Mitsubishi — motorsport museum, Evo II" + AE), (MUS % "evo5", "Mitsubishi — motorsport museum, Evo V" + AE), (MUS % "evo6", "Mitsubishi — motorsport museum, Evo VI" + AE), (NHTSA, "NHTSA — recall register"), (HPA, "HP Academy — crankwalk"),
           (PH, "PistonHeads — Evo IX buying guide"), (PK, "Parkers — running costs"), (GRM, "Grassroots Motorsports — buyer's guide")],
  facts=[("Anti-lag, even on the road", "The Evo IV and V manual describes a system that came from rallying. After full throttle, it blows air into the manifold when you lift off, so the turbo keeps spinning. Switch on the anti-lag above to hear the racing version.", TIM, "Mitsubishi — Evo IV and V technical manual" + AE),
         ("Porsche bought the idea", "The Silent Shaft balance shafts were used under license by Porsche, Volvo and Chrysler, according to Motor-Fan.", MFB, "Motor-Fan — balance shafts (Japanese)"),
         ("At different heights", "Mitsubishi's trick: the two shafts are not at the same level in the block. That also calms the engine's rocking motion.", MFB, "Motor-Fan — balance shafts (Japanese)"),
         ("A turbine half as dense", "Titanium aluminide has about half the density of the usual turbine metal. So the turbo spins up faster.", TIAL, "Mitsubishi Heavy Industries — 2000 paper (Japanese)"),
         ("Stuck at 280 PS", "Japanese makers had agreed not to advertise more than 280 PS, from 1989 to 2004.", BC280, "Best Car — the 280 PS limit (Japanese)"),
         ("Over 300 hp in reality", "Mitsubishi UK found that the Evo IX made more than 300 hp. It was sold there as the FQ-300.", EVO, "Evo — the Lancer Evo IX"),
         ("405 hp in the showroom", "The British FQ-400 drew 405 hp from its 2 liters, more than 200 hp per liter.", PH4, "PistonHeads — the FQ-400"),
         ("The same engine in an SUV", "Mitsubishi also fitted the turbo 4G63 to the Airtrek, a family SUV, with 240 PS.", AIR, "Mitsubishi — Airtrek data sheet (Japanese)" + AE),
         ("2,000 hp for drag racing", "A modified Eclipse, with an engine derived from the 4G63, covered the quarter mile in 6.20 s in 2018. It was then a record for a four-cylinder.", DZ, "Dragzine — the 2018 record")],
  papers_lead="Two papers on the Evo VI's turbine, one on the balance shafts.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Four combustions every two turns, one per half turn: a raspy, eager sound, drier than a boxer's.",
         "admission": "A single throttle. What you mostly hear is the turbo breathing in.",
         "distribution": "Two belt-driven camshafts, and 16 valves with hydraulic clearance adjustment.",
         "turbos": "A single twin-scroll turbo: it keeps the gases of cylinders 1 and 4 apart from those of 2 and 3, so it spins up faster.",
         "echappement": "With anti-lag on, lift off above 2,400 rpm: the exhaust bangs and the turbo keeps blowing."}),
}
