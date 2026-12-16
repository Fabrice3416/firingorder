# Bugatti 8.0 W16 (Veyron, Chiron, Mistral). Facts checked 14 Dec 2026 (Bugatti releases, EPA filing 2022, NHTSA, press; no Wikipedia). Re-checked 16 Dec 2026: Destrier one-off (Aug 2026) added.
# Not shown because unsourced or contradictory: main bearings, Veyron idle/redline/compression, a single weight, chain end.
# Traps: 490 km/h = one direction only. Chiron turbos are sequential AND parallel ("two-stage" is only a name). Port injection, not direct.
# Firing order comes from one magazine (MOTOR); it fits the geometry (n and n+8 are 90 degrees apart). One-off cars may still use the engine.
TEMPLATE, SLUG = "vr38", "w16"
FORBIDDEN = ["VR38", "Nissan", "GT-R", "NISMO", "NR35", "R35", "vr38.html", 'data-v="v6"', "Takumi", "takumi"]
N = "https://newsroom.bugatti.com/press-releases/"
LAST = N + "bugatti-w16-engine-the-last-of-its-kind"
EPA = "https://dis.epa.gov/otaqpub/display_file.jsp?docid=53718&flag=1"
SHAPED = "https://newsroom.bugatti.com/api/en/press-releases/pdf/shaped-by-speed-the-cutting-edge-technology-behind-worlds-fastest-and-most-luxurious-grand-tourisme"
SS21 = N + "the-bugatti-chiron-super-sport-the-quintessence-of-luxury-and-speed"
G16 = N + "geneva-international-motor-show-2016"
G15 = N + "geneva-international-motor-show-2015"
TECH = "https://web.archive.org/web/2023/https://www.bugatti.com/en/classic-icons/bugatti-veyron-technology"
BRO = "https://xr793.com/wp-content/uploads/2021/01/2008-Bugatti-Veyron-16.4.pdf"
SPEC = "https://bugattirevue.com/revue56/chiron-specs-uk.pdf"
DREAM = N + "the-molsheim-dream-factory"
HIST = N + "15-years-of-bugatti-veyron-how-it-all-began"
R407 = N + "407-kmh-a-milestone-in-automotive-history"
R431 = N + "landspeed-worldrecord-with-the-bugatti-veyron-16-4-super-sport"
R490 = N + "bugatti-breaks-the-300-mph-barrier"
R453 = N + "a-record-breaking-force-of-nature"
DYNO = N + "bugatti-chiron-super-sport-producing-1618-ps-on-the-dynamometer"
BOL = N + "bugatti-bolide-enters-next-phase-of-testing"
ULT = N + "celebrating-the-end-of-the-incomparable-chiron-era"
MIST = N + "the-last-of-its-kind-bugatti-marks-the-end-of-production-of-the-w16-mistral"
FKP = N + "bugatti-fkp-hommage-honoring-veyron"
DEST = N + "the-bugatti-destrier-a-sculpture-of-speed"
TOUR = "https://newsroom.bugatti.com/api/en/press-releases/pdf/the-bugatti-tourbillon-an-automotive-icon-pour-leternite"
CONSO = "https://www.bugatti.com/en/legals/fuel-consumption"
R199 = "https://static.nhtsa.gov/odi/rcl/2016/RCLRPT-16V199-6649.PDF"
MOTOR = "https://www.whichcar.com.au/features/geek-speak-bugattis-lethal-w16"
TG = "https://www.topgear.com/car-news/big-reads/secrets-behind-bugatti-veyron-heres-real-story-car-changed-everything"
TG1 = "https://www.topgear.com/car-news/supercars/why-bugatti-only-broke-300mph-one-direction"
AC = "https://www.autocar.co.uk/car-news/features/how-bugatti-chiron-became-first-300mph-road-car"
ACN = "https://www.autocar.co.uk/node/81203"
M1C = "https://www.motor1.com/news/385424/bugatti-veyron-high-maintenance-costs/"
AB = "https://www.autobild.de/artikel/bugatti-veyron-2005-so-hoch-sind-die-servicekosten-22681957.html"
IT = "https://www.irishtimes.com/life-and-style/motors/industry-s-worst-flops-cost-20bn-1.1622109"
PAPERS = [("https://doi.org/10.1007/s38313-016-0179-y", "The 16-cylinder High-performance Engine in the Bugatti Chiron", "W. Dürheimer, W. Netuschil, A. Kurowski, G. Gries (Bugatti) · MTZ worldwide 78 (3), 2017",
           "Le moteur de la Chiron présenté par ses ingénieurs. Payant.", "The Chiron's engine presented by its engineers. Paywalled."),
          ("https://patents.google.com/patent/US6076489A/en", "V-type internal combustion engine arrangement (US 6,076,489)", "Deutsch, Metzner, Meyer-Hessing (Volkswagen) · 2000",
           "Le brevet derrière les moteurs en W de Volkswagen : deux petits V serrés sur un seul vilebrequin. Gratuit, avec les dessins. L'exemple est un 8 cylindres.", "The patent behind Volkswagen's W engines: two narrow Vs on a single crankshaft. Free, with drawings. The example is an 8-cylinder."),
          ("https://doi.org/10.1007/s38313-015-0099-2", "The New W12-TSI Engine of the Volkswagen Group", "Eichler, Demmelbauer-Ebner, Strobel, Kühlmeyer · MTZ worldwide, 2016",
           "Le petit cousin à 12 cylindres. Payant.", "The smaller, 12-cylinder cousin. Paywalled."),
          ("https://doi.org/10.4271/1999-01-0204", "Ion Current Sensing for Spark Ignition Engines", "Förster, Günther, Ketterer, Wald · SAE 1999-01-0204, 1999",
           "Comment une bougie peut « écouter » la combustion. Étude générale, pas de Bugatti. Payant.", "How a spark plug can \"listen\" to combustion. A general study, not by Bugatti. Paywalled.")]
ORDER = "1-14-9-4-7-12-15-6-13-8-3-16-11-2-5-10"

C = {
"fr": dict(
  engine="w16", maker="Bugatti", name="W16", num="17", years="Bugatti · 2005 – 2026", title="Bugatti W16 (Veyron et Chiron)",
  desc="Le W16 des Bugatti Veyron et Chiron éclaté pièce par pièce : 16 cylindres, quatre turbos, de 1 001 à 1 600 ch. Ses forces, ses défauts et son son.",
  sub="W16 · 8,0 L · quatre turbos · carter sec",
  intro="Seize cylindres, quatre turbos, 1 001 ch dès la première version et 1 600 ch à la fin. Le moteur des Bugatti Veyron et Chiron est fait de deux V8 très serrés, posés sur un seul vilebrequin. Il n'est pas plus long qu'un V12 classique. La production en série s'est arrêtée en juillet 2026.",
  spec_title="1 500 ch · Bugatti Chiron",
  specs=[("Architecture", "W16, 64 s. · 2 blocs à 90°"), ("Cylindrée", "7 993 cm³"), ("Alésage × course", "86 × 86 mm"), ("Compression", "8,3 : 1"), ("Puissance", "1 500 ch à 6 700 tr/min"),
         ("Couple", "1 600 N·m de 2 000 à 6 000 tr/min"), ("Ralenti", "650 tr/min"), ("Ordre d'allumage (selon MOTOR)", ORDER), ("Consommation officielle", "25,2 L/100 km · cycle WLTP")],
  lab=[("Suralimentation", "turbo", [("quadseq", "Chiron : 2 puis 4 turbos"), ("quad", "Veyron : les 4 ensemble"), ("bi", "2 turbos"), ("aucune", "Aucune")]), ("Architecture", "cyl", [("w16", "W16"), ("10", "V10"), ("8", "V8")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read=f"Configuration : W16 · ordre d'allumage {ORDER} · deux turbos, puis quatre · échappement d'origine",
  note="Vue isométrique · Bugatti W16 d'origine (Chiron)", idle=(650, "650 tr/min", 6700),
  why_title="Pourquoi il ne ressemble à aucun autre",
  why=[("La forme", "Deux V8 en un", "Dans chaque bloc, les cylindres sont décalés en deux rangées, avec seulement 15° entre elles. Les deux blocs sont ensuite posés à 90° l'un de l'autre. Résultat : 16 cylindres dans 71 cm de long."),
       ("Les turbos", "Deux, puis quatre", "Sur la Veyron, les quatre turbos soufflent toujours ensemble. Sur la Chiron, deux démarrent seuls pour réagir plus vite, et les deux autres les rejoignent vers 3 800 tr/min."),
       ("La chaleur", "Dix radiateurs", "Pour 1 200 ch envoyés aux roues, il faut évacuer l'équivalent de 2 400 ch de chaleur, selon Bugatti. C'est pour cela que la voiture porte dix radiateurs.")],
  gripes=[("Un entretien hors de prix", "Vidanger une Veyron demande d'ouvrir 16 bouchons et de démonter les roues arrière. Le propriétaire Manny Khoshbin parle d'environ 25 000 dollars par an, et de 38 000 dollars pour un jeu de pneus."),
          ("Changer les bougies : 40 à 50 heures", "C'est le temps donné par Bugatti à Auto Bild pour la Veyron. Il faut démonter une bonne partie de l'arrière."),
          ("Lourd et assoiffé", "Une Veyron pèse 1 888 kg, une Chiron 1 995 kg. À fond, la Chiron vide son réservoir de 100 litres en neuf minutes environ, selon Autocar."),
          ("Un gouffre financier", "Un analyste du cabinet Bernstein a estimé que Volkswagen perdait 4,6 millions d'euros sur chaque Veyron. C'est une estimation, pas un chiffre de Volkswagen."),
          ("Deux ans de retard", "Promise pour 2003, la Veyron n'est arrivée qu'à la fin de 2005, après de gros soucis de mise au point."),
          ("Peu de rappels, un seul près du moteur", "En 2016, 13 Veyron ont été rappelées aux États-Unis : un câble de l'alternateur pouvait se corroder et chauffer. Aucun cas n'avait été signalé sur la route.")],
  timeline=[("1997", "Dans un train japonais, Ferdinand Piëch, patron de Volkswagen, dessine sur une enveloppe un moteur à 18 cylindres."),
            ("1998", "Volkswagen achète les droits de la marque Bugatti et présente l'EB 118, avec un moteur 18 cylindres."),
            ("2000", "Le W16 remplace le 18 cylindres sur le prototype EB 16.4 Veyron, à Paris."),
            ("2001", "Premier passage au banc d'essai : les 1 001 ch sont là tout de suite, selon Bugatti."),
            ("2005", "Le 19 avril, la Veyron atteint 407 km/h à Ehra-Lessien. La production commence en septembre."),
            ("2010", "Pendant l'été, la Veyron Super Sport de 1 200 ch roule à 431 km/h, moyenne de deux passages en sens opposés."),
            ("2016", "La Chiron arrive avec 1 500 ch et ses turbos en deux temps."),
            ("2019", "Le 2 août, Andy Wallace atteint 490,484 km/h avec une Chiron de préproduction, dans un seul sens."),
            ("2021", "La Chiron Super Sport passe à 1 600 ch."),
            ("2024", "La 500e et dernière Chiron sort de l'atelier en mai. En novembre, le W16 Mistral roule à 453,91 km/h sans toit."),
            ("2026", "Le 16 juillet, Bugatti annonce la fin du W16 Mistral, 99 voitures, la dernière série avec ce moteur. La Tourbillon prend la suite avec un V16 sans turbo.")],
  sources=[(LAST, "Bugatti — l'hommage au W16 (2022)"), (EPA, "Agence américaine EPA — dossier officiel de la Chiron 2022"), (G15, "Bugatti — dossier de presse 2015"), (G16, "Bugatti — lancement de la Chiron (2016)"), (SPEC, "Bugatti — fiche de la Chiron (2016, copie)"), (BRO, "Bugatti — brochure de la Veyron (2007, copie)"),
           (TECH, "Bugatti — la technique de la Veyron (copie archivée)"), (SS21, "Bugatti — la Chiron Super Sport (2021)"), (SHAPED, "Bugatti — la technique de la Super Sport"), (CONSO, "Bugatti — consommations officielles"), (HIST, "Bugatti — les débuts"), (R407, "Bugatti — 407 km/h"), (R431, "Bugatti — 431 km/h"), (R490, "Bugatti — 490 km/h"), (R453, "Bugatti — 453 km/h sans toit"),
           (ULT, "Bugatti — la dernière Chiron"), (MIST, "Bugatti — fin du W16 Mistral"), (FKP, "Bugatti — F.K.P. Hommage"), (TOUR, "Bugatti — la Tourbillon"), (MOTOR, "MOTOR — le W16 en détail, ordre d'allumage"), (TG, "Top Gear — l'histoire de la Veyron"), (TG1, "Top Gear — pourquoi un seul sens"), (ACN, "Autocar — la Chiron en chiffres"), (M1C, "Motor1 — coûts d'entretien"), (AB, "Auto Bild — les bougies (allemand)"), (IT, "Irish Times — l'étude Bernstein"), (R199, "NHTSA — rappel 16V-199")],
  facts=[("Deux personnes, six jours, 3 712 pièces", "Chaque moteur de Chiron a été monté à la main par deux personnes, dans une salle réservée de l'usine Volkswagen de Salzgitter.", LAST, "Bugatti — l'hommage au W16"),
         ("Il a fallu inventer le banc d'essai", "En 2001, aucun banc ne supportait une telle puissance. Bugatti a dû faire construire le sien.", LAST, "Bugatti — l'hommage au W16"),
         ("Les bougies écoutent", "Le moteur tourne trop rond pour les capteurs habituels. Ce sont donc les bougies qui surveillent chaque combustion, grâce à un petit courant électrique. Il n'y a aucun capteur de cliquetis.", EPA, "EPA — dossier de la Chiron 2022"),
         ("60 000 litres d'air par minute", "C'est ce que la Chiron avale à pleine puissance.", G16, "Bugatti — lancement de la Chiron"),
         ("Tout le liquide en trois secondes", "La pompe de la Chiron déplace 800 litres d'eau par minute. Les 37 litres du circuit en font donc le tour en trois secondes environ.", G16, "Bugatti — lancement de la Chiron"),
         ("Elle éclaire la ville", "Pendant l'essai final sur rouleaux, à Molsheim, la voiture produit du courant. Le surplus part dans le réseau local.", DREAM, "Bugatti — l'atelier de Molsheim"),
         ("Plus que promis", "Passée sur les rouleaux, une Chiron Super Sport a donné 1 618 ch au lieu de 1 600.", DYNO, "Bugatti — 1 618 ch au banc"),
         ("490 km/h, mais pas un record officiel", "Les records se mesurent dans les deux sens. Wallace n'a roulé que dans un seul, pour des raisons de sécurité.", AC, "Autocar — le récit du 490 km/h"),
         ("La Bolide garde ses quatre turbos ouverts", "Sur cette voiture de piste, les quatre turbos soufflent tout le temps, comme sur la Veyron. C'est plus léger, et le moteur y tourne toujours vite.", BOL, "Bugatti — essais de la Bolide"),
         ("Pas tout à fait fini", "Bugatti a encore montré des voitures uniques avec ce moteur : la F.K.P. Hommage en janvier 2026, puis la Destrier en août, bâtie sur la Bolide (1 600 ch).", DEST, "Bugatti — la Destrier (2026)")],
  papers_lead="Le premier article porte sur ce moteur. Les trois autres expliquent les idées qu'il utilise. Seul le brevet est gratuit.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Seize combustions tous les deux tours, une tous les huitièmes de tour. Elles se chevauchent : un grondement continu plutôt que des coups séparés.",
         "admission": "À fond, la Chiron avale 60 000 litres d'air par minute. On entend un souffle énorme.",
         "distribution": "Quatre arbres à cames entraînés par chaîne et 64 soupapes.",
         "turbos": "Deux turbos d'abord, puis les deux autres vers 3 800 tr/min : écoutez le second sifflement arriver.",
         "echappement": "De chaque côté, les explosions arrivent à intervalles irréguliers. C'est ce qui donne ce grognement."}),
"en": dict(
  engine="w16", maker="Bugatti", name="W16", num="17", years="Bugatti · 2005 – 2026", title="Bugatti W16 (Veyron and Chiron)",
  desc="The W16 of the Bugatti Veyron and Chiron exploded piece by piece: 16 cylinders, four turbos, from 1,001 to 1,600 PS. Its strengths, its faults and its sound.",
  sub="W16 · 8.0 L · quad-turbo · dry sump",
  intro="Sixteen cylinders, four turbos, 1,001 PS in its very first version and 1,600 PS at the end. The engine of the Bugatti Veyron and Chiron is made of two very narrow V8s sitting on a single crankshaft. It is no longer than an ordinary V12. Series production ended in July 2026.",
  spec_title="1,500 PS · Bugatti Chiron",
  specs=[("Layout", "W16, 64 v. · 2 blocks at 90°"), ("Displacement", "7,993 cc"), ("Bore × stroke", "86 × 86 mm"), ("Compression", "8.3 : 1"), ("Power", "1,500 PS (1,479 hp) at 6,700 rpm"),
         ("Torque", "1,600 N·m from 2,000 to 6,000 rpm"), ("Idle", "650 rpm"), ("Firing order (per MOTOR)", ORDER), ("Official fuel use", "25.2 L/100 km · WLTP cycle")],
  lab=[("Forced induction", "turbo", [("quadseq", "Chiron: 2 then 4 turbos"), ("quad", "Veyron: all 4 together"), ("bi", "2 turbos"), ("aucune", "None")]), ("Layout", "cyl", [("w16", "W16"), ("10", "V10"), ("8", "V8")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read=f"Setup: W16 · firing order {ORDER} · two turbos, then four · stock exhaust",
  note="Isometric view · Stock Bugatti W16 (Chiron)", idle=(650, "650 rpm", 6700),
  why_title="Why it is like no other",
  why=[("The shape", "Two V8s in one", "Inside each block, the cylinders are staggered in two rows, only 15° apart. The two blocks then sit at 90° to each other. The result: 16 cylinders in 71 cm of length."),
       ("The turbos", "Two, then four", "On the Veyron, all four turbos always blow together. On the Chiron, two start alone to respond faster, and the other two join them at about 3,800 rpm."),
       ("The heat", "Ten radiators", "For every 1,200 PS sent to the wheels, the equivalent of 2,400 PS of heat has to be carried away, according to Bugatti. That is why the car has ten radiators.")],
  gripes=[("Ruinous upkeep", "Changing a Veyron's oil means opening 16 drain plugs and taking off the rear wheels. Owner Manny Khoshbin talks of about $25,000 a year, and $38,000 for a set of tires."),
          ("Changing the spark plugs: 40 to 50 hours", "That is the time Bugatti gave Auto Bild for the Veyron. Much of the rear of the car has to come apart."),
          ("Heavy and thirsty", "A Veyron weighs 1,888 kg, a Chiron 1,995 kg. Flat out, the Chiron empties its 100-liter tank in about nine minutes, according to Autocar."),
          ("A financial black hole", "An analyst at Bernstein estimated that Volkswagen lost 4.6 million euros on every Veyron. That is an estimate, not a Volkswagen figure."),
          ("Two years late", "Promised for 2003, the Veyron only arrived at the end of 2005, after serious development trouble."),
          ("Few recalls, only one near the engine", "In 2016, 13 Veyrons were recalled in the US: an alternator cable could corrode and overheat. No case had been reported on the road.")],
  timeline=[("1997", "On a Japanese train, Volkswagen boss Ferdinand Piëch sketches an 18-cylinder engine on an envelope."),
            ("1998", "Volkswagen buys the rights to the Bugatti name and shows the EB 118, with an 18-cylinder engine."),
            ("2000", "The W16 replaces the 18-cylinder in the EB 16.4 Veyron concept, in Paris."),
            ("2001", "First run on the test bench: the 1,001 PS are there straight away, according to Bugatti."),
            ("2005", "On April 19, the Veyron reaches 407 km/h at Ehra-Lessien. Production starts in September."),
            ("2010", "That summer, the 1,200 PS Veyron Super Sport does 431 km/h, the average of two runs in opposite directions."),
            ("2016", "The Chiron arrives with 1,500 PS and turbos that come in two steps."),
            ("2019", "On August 2, Andy Wallace reaches 490.484 km/h (304.773 mph) in a pre-production Chiron, in one direction only."),
            ("2021", "The Chiron Super Sport goes to 1,600 PS."),
            ("2024", "The 500th and last Chiron leaves the workshop in May. In November, the W16 Mistral does 453.91 km/h with no roof."),
            ("2026", "On July 16, Bugatti announces the end of the W16 Mistral, 99 cars, the last series with this engine. The Tourbillon takes over with a V16 that has no turbo.")],
  sources=[(LAST, "Bugatti — tribute to the W16 (2022)"), (EPA, "US EPA — official filing for the 2022 Chiron"), (G15, "Bugatti — 2015 press kit"), (G16, "Bugatti — Chiron launch (2016)"), (SPEC, "Bugatti — Chiron data sheet (2016, copy)"), (BRO, "Bugatti — Veyron brochure (2007, copy)"),
           (TECH, "Bugatti — Veyron technology (archived copy)"), (SS21, "Bugatti — the Chiron Super Sport (2021)"), (SHAPED, "Bugatti — Super Sport technology"), (CONSO, "Bugatti — official fuel consumption"), (HIST, "Bugatti — how it began"), (R407, "Bugatti — 407 km/h"), (R431, "Bugatti — 431 km/h"), (R490, "Bugatti — 490 km/h"), (R453, "Bugatti — 453 km/h with no roof"),
           (ULT, "Bugatti — the last Chiron"), (MIST, "Bugatti — end of the W16 Mistral"), (FKP, "Bugatti — F.K.P. Hommage"), (TOUR, "Bugatti — the Tourbillon"), (MOTOR, "MOTOR — the W16 in detail, firing order"), (TG, "Top Gear — the story of the Veyron"), (TG1, "Top Gear — why only one direction"), (ACN, "Autocar — the Chiron in numbers"), (M1C, "Motor1 — running costs"), (AB, "Auto Bild — the spark plugs (German)"), (IT, "Irish Times — the Bernstein study"), (R199, "NHTSA — recall 16V-199")],
  facts=[("Two people, six days, 3,712 parts", "Each Chiron engine was built by hand by two people, in a room set aside for it at Volkswagen's Salzgitter plant.", LAST, "Bugatti — tribute to the W16"),
         ("The test bench had to be invented", "In 2001, no bench could cope with that much power. Bugatti had to have its own built.", LAST, "Bugatti — tribute to the W16"),
         ("The spark plugs listen", "The engine runs too smoothly for the usual sensors. So the spark plugs themselves watch each combustion, using a tiny electric current. There is no knock sensor at all.", EPA, "EPA — 2022 Chiron filing"),
         ("60,000 liters of air a minute", "That is what the Chiron swallows at full power.", G16, "Bugatti — Chiron launch"),
         ("All the coolant in three seconds", "The Chiron's pump moves 800 liters of water a minute. So the 37 liters in the circuit go all the way round in about three seconds.", G16, "Bugatti — Chiron launch"),
         ("It powers the town", "During the final test on rollers, in Molsheim, the car generates electricity. The surplus goes to the local grid.", DREAM, "Bugatti — the Molsheim workshop"),
         ("More than promised", "On the rollers, a Chiron Super Sport gave 1,618 PS instead of 1,600.", DYNO, "Bugatti — 1,618 PS on the dyno"),
         ("490 km/h, but not an official record", "Records are measured in both directions. Wallace only ran in one, for safety reasons.", AC, "Autocar — the story of the 490 km/h run"),
         ("The Bolide keeps all four turbos open", "On this track car, all four turbos blow all the time, as on the Veyron. It is lighter, and the engine always spins fast there.", BOL, "Bugatti — Bolide testing"),
         ("Not quite over", "Bugatti has kept showing one-off cars with this engine: the F.K.P. Hommage in January 2026, then the Destrier in August, built on the Bolide (1,600 PS).", DEST, "Bugatti — the Destrier (2026)")],
  papers_lead="The first paper is about this engine. The other three explain ideas it uses. Only the patent is free.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Sixteen combustions every two turns, one every eighth of a turn. They overlap: a continuous roar rather than separate beats.",
         "admission": "Flat out, the Chiron swallows 60,000 liters of air a minute. You hear an enormous rush.",
         "distribution": "Four camshafts driven by chain, and 64 valves.",
         "turbos": "Two turbos first, then the other two at about 3,800 rpm: listen for the second whistle joining in.",
         "echappement": "On each side, the combustions arrive at uneven intervals. That is what gives the growl."}),
}
