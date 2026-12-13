# Nissan VR38DETT (GT-R R35). Facts checked 13 Dec 2026 (Nissan releases and manuals, NHTSA, Motor Fan, road tests; no Wikipedia).
# Not shown because unsourced: engine weight, idle speed, boost pressure, crank/rod/piston/head materials, "runs without coolant".
# Traps: 7:08.679 = NISMO with track options, 30 Sept 2013. GT1 and GT500 cars used OTHER engines.
TEMPLATE, SLUG = "lfa", "vr38"
FORBIDDEN = ["LFA", "1LR", "Lexus", "Yamaha", "V10", "Toyota", "Sango", "lfa.html", 'data-v="10"']
N = "https://global.nissannews.com/"
EN07 = N + "en/releases/071024-01-e"
END = N + "en/releases/nissan-bids-fond-farewell-to-r35-gt-r-as-final-vehicle-rolls-off-the-line"
UK08 = "https://uk.nissannews.com/en-GB/releases/nissan-gt-r-the-supercar-for-anyone-anytime-anywhere"
EU17 = "https://europe.nissannews.com/en-GB/releases/release-146079"
OM = "https://www.nissanusa.com/content/dam/Nissan/us/manuals-and-guides/gtr/2024/2024-nissan-gtr-owner-manual.pdf"
JP10 = N + "en/releases/101018-01-e"
NIS = N + "en/releases/131119-02-e"
RING = N + "en/releases/131119-04-e"
RING9 = N + "en/releases/090514-01-e"
GT3 = N + "en/releases/2018-nissan-gt-r-nismo-gt3-to-go-on-sale"
DRIFT = N + "en/releases/nissan-gt-r-breaks-the-guinness-world-records-title-for-fastest-drift"
JUKE = "https://uk.nissannews.com/en-GB/releases/nissan-juke-r-tough-r-than-the-rest"
NMRP = N + "en/releases/170914-01-e"
AT = "https://www.nissan.at/content/dam/Nissan/at/brochures/pkw/gt-r-broschuere-preisliste.pdf"
TSB = "https://static.nhtsa.gov/odi/tsbs/2015/MC-10192544-9999.pdf"
MFA = "https://motor-fan.jp/article/13587/"
MFGT1 = "https://motor-fan.jp/article/9229/"
JAL = "https://www.jalopnik.com/this-is-nissans-gt-r-launch-control-warranty-settlement-5565919/"
EVOB = "https://www.evo.co.uk/nissan/gtr/6211/nissan-gt-r-buying-guide"
PH = "https://www.pistonheads.com/news/ph-buying-guide-contents/nissan-gt-r-buying-guide-powertrain/31258"
PHJ = "https://www.pistonheads.com/news/blog/ph-in-japan-blog-diary/28869"
CD = "https://www.caranddriver.com/reviews/a15151521/2009-nissan-gt-r-road-test/"
ACEU = "https://www.autocar.co.uk/car-news/new-cars/official-nissan-gt-r-axed-europe-after-13-years-sale"
US09 = "https://usa.nissannews.com/en-US/releases/release-a1ec08fe036646658644e32db430fcaf-2009-nissan-gt-r-press-kit-2"
US24 = "https://usa.nissannews.com/en-US/releases/2024-nissan-gt-r-pricing"
PAPERS = [("https://doi.org/10.4271/2009-01-1067", "The New High-Performance V6 Gasoline Turbocharged Engine from NISSAN", "H. Ichikawa, N. Nakada, J. Yajima (Nissan) · SAE 2009-01-1067, 2009",
           "Le moteur présenté par ses ingénieurs : pourquoi un V6, et pourquoi des cylindres sans chemises.", "The engine presented by its engineers: why a V6, and why cylinders without liners."),
          ("https://doi.org/10.4271/2021-01-0343", "Stainless Steel Thermal Spray Coating of Cylinder Bores for VC-Turbo Engine", "H. Hirayama et al. (Nissan) · SAE 2021-01-0343, 2021",
           "La suite de cette technique chez Nissan, sur un autre moteur.", "Where Nissan took this technique next, on another engine."),
          ("https://doi.org/10.1007/s11666-020-01011-y", "CFD Enhanced Thermal Spray Process for Coating of Cylinder Bores of Car Engines", "Schilder, Garling, Reimer et al. · Journal of Thermal Spray Technology, 2020",
           "Comment on projette du métal fondu dans un cylindre. Étude générale, pas de Nissan.", "How molten metal is sprayed inside a cylinder. A general study, not by Nissan.")]

C = {
"fr": dict(
  engine="vr38", maker="Nissan", name="VR38DETT", num="14", years="Nissan · 2007 – 2025", title="Nissan VR38DETT (GT-R R35)",
  desc="Le V6 biturbo de la Nissan GT-R R35 éclaté pièce par pièce : 480 ch au lancement, 600 ch en NISMO, monté à la main par neuf maîtres artisans. Ses forces, ses défauts et son son.",
  sub="V6 à 60° · 3,8 L · biturbo · injection indirecte",
  intro="Le V6 de la GT-R R35, celui qui a pris la suite du fameux RB26. Deux turbos, un par rangée de cylindres, et des cylindres sans chemises, recouverts d'une couche de métal de 0,15 mm. En dix-huit ans, neuf personnes seulement ont monté les moteurs des quelque 48 000 voitures.",
  spec_title="480 ch · GT-R 2007 (Japon)",
  specs=[("Architecture", "V6 à 60°, 24 s."), ("Cylindrée", "3 799 cm³"), ("Alésage × course", "95,5 × 88,4 mm"), ("Compression", "9,0 : 1"), ("Puissance", "480 ch à 6 400 tr/min"),
         ("Couple", "588 N·m de 3 200 à 5 200 tr/min"), ("Zone rouge", "7 000 tr/min"), ("Ordre d'allumage", "1-2-3-4-5-6"), ("Consommation officielle", "13,2 L/100 km · GT-R 2017, norme européenne")],
  lab=[("Architecture", "cyl", [("v6", "V6"), ("6", "6 en ligne")]), ("Suralimentation", "turbo", [("bi", "Biturbo"), ("simple", "Un gros turbo"), ("aucune", "Aucune")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : V6 · ordre d'allumage 1-2-3-4-5-6 · biturbo · échappement d'origine",
  note="Vue isométrique · Nissan VR38DETT d'origine (GT-R R35)", idle=(850, "850 tr/min", 6900),
  why_title="Pourquoi il a fait trembler les supercars",
  why=[("Le couple", "Plat comme une table", "588 N·m disponibles de 3 200 à 5 200 tr/min. Pas besoin de chercher les tours : la poussée est là presque tout le temps."),
       ("Les cylindres", "0,15 mm de métal", "Au lieu de chemises en fonte de 2,6 mm, Nissan projette une fine couche de métal fondu dans le bloc en aluminium. Environ 3 kg de gagnés selon Nissan, et une chaleur mieux évacuée."),
       ("La marge", "De 480 à 600 ch", "Dix-huit ans de carrière sans changer de moteur : 530, 550, puis 570 ch, et 600 ch pour la version NISMO.")],
  gripes=[("Le launch control et la garantie", "Sur les premières voitures, le départ canon se faisait sans l'antidérapage, et des propriétaires américains ont eu des boîtes cassées et une garantie refusée. Une action en justice s'est conclue par un accord en 2010 : nouveau logiciel pour la boîte, sans que Nissan reconnaisse de faute. Le problème venait de la boîte, pas du moteur."),
          ("Le bruit de la cloche", "Un roulement au bout de l'arbre du volant moteur prend du jeu et fait un bruit de ferraille. Nissan a publié une réparation pour des voitures de 2009 à 2012, et il faut sortir le moteur."),
          ("Un son trop discret", "PistonHeads note que l'échappement trop calme est à peu près le seul reproche des clients. À partir de 2017, Nissan ajoute même du son par les haut-parleurs."),
          ("Un entretien exigeant", "Sur les premières voitures, une révision tous les six mois au Royaume-Uni. Nissan demande aussi des contrôles réguliers des réglages de la boîte."),
          ("Lourde, gourmande, de plus en plus chère", "Plus de 1 700 kg, et un prix américain passé de 69 850 dollars au lancement à 121 090 dollars en 2024.")],
  timeline=[("2005", "Nissan montre la GT-R Proto au salon de Tokyo."),
            ("2007", "La GT-R R35 est lancée en octobre et mise en vente au Japon le 6 décembre."),
            ("2008", "En avril, une GT-R de série boucle le Nürburgring en 7 min 29 s. Les ventes américaines commencent en juillet."),
            ("2010", "Le moteur passe à 530 ch, puis à 550 ch un an plus tard."),
            ("2013", "La GT-R NISMO, 600 ch, signe 7 min 8 s 679 au Nürburgring, avec des options de piste."),
            ("2015", "La GT-R NISMO GT3, qui garde ce V6, gagne les 12 Heures de Bathurst."),
            ("2016", "Record Guinness du drift le plus rapide : 304,96 km/h, avec une voiture préparée à 1 380 ch. La même année, la GT-R de route passe à 570 ch."),
            ("2022", "Fin des ventes en Europe, à cause des nouvelles règles sur le bruit."),
            ("2025", "La dernière GT-R R35 sort d'usine le 26 août.")],
  sources=[(EN07, "Nissan — lancement de la GT-R (2007)"), (UK08, "Nissan — dossier technique (2008)"), (OM, "Nissan — manuel de la GT-R 2024"), (JP10, "Nissan — la version 530 ch (2010)"), (NIS, "Nissan — la GT-R NISMO (2013)"),
           (RING9, "Nissan — les temps au Nürburgring (2009)"), (RING, "Nissan — le tour de 2013"), (EU17, "Nissan — dossier de presse 2017"), (AT, "Nissan Autriche — brochure (allemand)"), (GT3, "Nissan — la GT3"), (DRIFT, "Nissan — le record de drift"),
           (END, "Nissan — fin de production (2025)"), (US09, "Nissan — prix américain 2009"), (US24, "Nissan — prix américain 2024"), (TSB, "Nissan — bulletin sur la cloche (hébergé par la NHTSA)"), (JAL, "Jalopnik — l'accord de 2010"), (CD, "Car and Driver — essai 2009"),
           (PH, "PistonHeads — guide d'achat"), (EVOB, "Evo — guide d'achat"), (ACEU, "Autocar — l'arrêt en Europe")],
  facts=[("Neuf personnes, 48 000 voitures", "Nissan appelle ces maîtres artisans des « takumi ». Chacun monte un moteur entier à la main, puis y pose une plaque à son nom.", END, "Nissan — fin de production (2025)"),
         ("Une salle sans air comprimé", "Les moteurs sont montés dans une salle propre, à température constante. Les outils sont électriques, pour ne pas souffler de poussière dans le moteur.", PHJ, "PistonHeads — visite de l'usine"),
         ("Le moteur devant, la boîte derrière", "La boîte de vitesses est à l'arrière, pour équilibrer les masses. Il faut donc deux arbres de transmission : un vers l'arrière, un qui revient vers les roues avant.", CD, "Car and Driver — essai 2009"),
         ("Turbo et collecteur en une pièce", "Chaque turbo, fabriqué par IHI, forme un seul ensemble avec le collecteur d'échappement.", MFA, "Motor Fan — le VR38 en détail (japonais)"),
         ("Un arbre à travers le carter", "L'arbre qui entraîne les roues avant traverse le carter d'huile, fait en magnésium pour rester léger, selon Motor Fan.", MFA, "Motor Fan — le VR38 en détail (japonais)"),
         ("Il se protège du froid", "Tant que le liquide de refroidissement est sous 70 °C environ, la voiture limite volontairement la puissance. Le manuel précise que ce n'est pas une panne.", OM, "Nissan — manuel de la GT-R 2024"),
         ("Toutes les GT-R de course n'ont pas ce V6", "Celle du championnat du monde GT1 avait un V8 de 5,6 litres sans turbo. La GT3, elle, garde le VR38.", MFGT1, "Motor Fan — le moteur de la GT1 (japonais)"),
         ("Un Juke avec ce moteur", "Nissan a monté ce V6 de 485 ch dans deux prototypes de son petit SUV, autorisés à rouler sur route : les Juke-R.", JUKE, "Nissan — le Juke-R (2012)"),
         ("De la GT-R à la voiture de famille", "La technique des cylindres sans chemises est ensuite passée sur des moteurs bien plus ordinaires, comme ceux du Juke.", NMRP, "Nissan — la projection sur cylindres (2017)")],
  papers_lead="Le premier article porte sur ce moteur, les deux autres sur les cylindres recouverts de métal projeté. Les articles de la SAE sont payants.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Six combustions tous les deux tours, une tous les tiers de tour : un grondement grave plutôt qu'un cri.",
         "admission": "Deux admissions séparées, une par rangée. Les turbos étouffent une bonne partie du bruit d'aspiration.",
         "distribution": "Quatre arbres à cames entraînés par chaîne et 24 soupapes.",
         "turbos": "Deux turbos, un par rangée, qui montent ensemble. Leur sifflement et leur souffle couvrent presque tout le reste.",
         "echappement": "Un collecteur par rangée. Les turbos adoucissent les explosions, d'où une voix jugée trop discrète par certains."}),
"en": dict(
  engine="vr38", maker="Nissan", name="VR38DETT", num="14", years="Nissan · 2007 – 2025", title="Nissan VR38DETT (R35 GT-R)",
  desc="The Nissan R35 GT-R's twin-turbo V6 exploded piece by piece: 480 PS at launch, 600 PS as a NISMO, hand-built by nine master craftsmen. Its strengths, its faults and its sound.",
  sub="60° V6 · 3.8 L · twin-turbo · port injection",
  intro="The R35 GT-R's V6, the one that took over from the famous RB26. Two turbos, one for each bank of cylinders, and cylinders with no liners, coated with 0.15 mm of metal. In eighteen years, only nine people built the engines of some 48,000 cars.",
  spec_title="480 PS · 2007 GT-R (Japan)",
  specs=[("Layout", "60° V6, 24 v."), ("Displacement", "3,799 cc"), ("Bore × stroke", "95.5 × 88.4 mm"), ("Compression", "9.0 : 1"), ("Power", "480 PS (473 hp) at 6,400 rpm"),
         ("Torque", "588 N·m from 3,200 to 5,200 rpm"), ("Redline", "7,000 rpm"), ("Firing order", "1-2-3-4-5-6"), ("Official fuel use", "13.2 L/100 km · 2017 GT-R, European figure")],
  lab=[("Layout", "cyl", [("v6", "V6"), ("6", "Inline-6")]), ("Forced induction", "turbo", [("bi", "Twin-turbo"), ("simple", "One big turbo"), ("aucune", "None")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: V6 · firing order 1-2-3-4-5-6 · twin-turbo · stock exhaust",
  note="Isometric view · Stock Nissan VR38DETT (R35 GT-R)", idle=(850, "850 rpm", 6900),
  why_title="Why it worried the supercars",
  why=[("Torque", "Flat as a table", "588 N·m available from 3,200 to 5,200 rpm. No need to chase the revs: the push is there almost all the time."),
       ("The cylinders", "0.15 mm of metal", "Instead of 2.6 mm cast-iron liners, Nissan sprays a thin layer of molten metal inside the aluminium block. That saves about 3 kg according to Nissan, and carries heat away better."),
       ("The margin", "From 480 to 600 PS", "Eighteen years without changing engine: 530, 550, then 570 PS, and 600 PS for the NISMO version.")],
  gripes=[("Launch control and the warranty", "On early cars, the fastest start was done with stability control off, and some US owners ended up with broken gearboxes and refused warranties. A lawsuit ended in a settlement in 2010: new gearbox software, with no admission of fault by Nissan. The trouble was in the gearbox, not the engine."),
          ("The bellhousing rattle", "A bearing at the end of the flywheel shaft gets loose and rattles. Nissan issued a repair for some 2009 to 2012 cars, and the engine has to come out."),
          ("Too quiet", "PistonHeads notes that the hushed exhaust is about the only complaint from owners. From 2017, Nissan even adds sound through the speakers."),
          ("Demanding upkeep", "On early cars, a service every six months in the UK. Nissan also asks for regular checks of the gearbox settings."),
          ("Heavy, thirsty, ever more expensive", "More than 1,700 kg, and a US price that went from $69,850 at launch to $121,090 in 2024.")],
  timeline=[("2005", "Nissan shows the GT-R Proto at the Tokyo motor show."),
            ("2007", "The R35 GT-R is launched in October and goes on sale in Japan on December 6."),
            ("2008", "In April, a production GT-R laps the Nürburgring in 7 min 29 s. US sales start in July."),
            ("2010", "The engine goes to 530 PS, then to 550 PS a year later."),
            ("2013", "The 600 PS GT-R NISMO sets 7 min 8.679 s at the Nürburgring, with track options fitted."),
            ("2015", "The GT-R NISMO GT3, which keeps this V6, wins the Bathurst 12 Hour."),
            ("2016", "Guinness record for the fastest drift: 304.96 km/h, with a car tuned to 1,380 hp. The same year, the road GT-R goes to 570 PS."),
            ("2022", "European sales end, because of new noise rules."),
            ("2025", "The last R35 GT-R leaves the factory on August 26.")],
  sources=[(EN07, "Nissan — GT-R launch (2007)"), (UK08, "Nissan — technical press pack (2008)"), (OM, "Nissan — 2024 GT-R owner's manual"), (JP10, "Nissan — the 530 PS version (2010)"), (NIS, "Nissan — GT-R NISMO (2013)"),
           (RING9, "Nissan — Nürburgring times (2009)"), (RING, "Nissan — the 2013 lap"), (EU17, "Nissan — 2017 press kit"), (AT, "Nissan Austria — brochure (German)"), (GT3, "Nissan — the GT3"), (DRIFT, "Nissan — the drift record"),
           (END, "Nissan — end of production (2025)"), (US09, "Nissan — 2009 US price"), (US24, "Nissan — 2024 US price"), (TSB, "Nissan — bellhousing bulletin (hosted by NHTSA)"), (JAL, "Jalopnik — the 2010 settlement"), (CD, "Car and Driver — 2009 road test"),
           (PH, "PistonHeads — buying guide"), (EVOB, "Evo — buying guide"), (ACEU, "Autocar — the end in Europe")],
  facts=[("Nine people, 48,000 cars", "Nissan calls these master craftsmen \"takumi\". Each one builds a whole engine by hand, then fixes a plate with their name on it.", END, "Nissan — end of production (2025)"),
         ("A room with no compressed air", "The engines are built in a clean room kept at a constant temperature. The tools are electric, so that no dust is blown into the engine.", PHJ, "PistonHeads — factory visit"),
         ("Engine in front, gearbox at the back", "The gearbox sits at the rear to balance the weight. So the car needs two driveshafts: one to the back, and one returning to the front wheels.", CD, "Car and Driver — 2009 road test"),
         ("Turbo and manifold in one", "Each turbo, made by IHI, forms a single unit with the exhaust manifold.", MFA, "Motor Fan — the VR38 in detail (Japanese)"),
         ("A shaft through the oil pan", "The shaft that drives the front wheels runs through the oil pan, made of magnesium to save weight, according to Motor Fan.", MFA, "Motor Fan — the VR38 in detail (Japanese)"),
         ("It protects itself from the cold", "While the coolant is below about 70 °C, the car holds its power back on purpose. The manual says this is not a fault.", OM, "Nissan — 2024 GT-R owner's manual"),
         ("Not every racing GT-R has this V6", "The one in the GT1 world championship had a 5.6-liter V8 with no turbo. The GT3 does keep the VR38.", MFGT1, "Motor Fan — the GT1 engine (Japanese)"),
         ("A Juke with this engine", "Nissan fitted this V6, with 485 hp, to two road-legal prototypes of its small SUV: the Juke-R.", JUKE, "Nissan — the Juke-R (2012)"),
         ("From the GT-R to the family car", "The technique of cylinders without liners then moved to far more ordinary engines, such as those of the Juke.", NMRP, "Nissan — sprayed cylinder bores (2017)")],
  papers_lead="The first paper is about this engine, the other two about cylinders coated with sprayed metal. The SAE papers are paywalled.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Six combustions every two turns, one every third of a turn: a deep rumble rather than a scream.",
         "admission": "Two separate intakes, one per bank. The turbos smother much of the intake noise.",
         "distribution": "Four camshafts driven by chain, and 24 valves.",
         "turbos": "Two turbos, one per bank, that spool up together. Their whistle and rush cover almost everything else.",
         "echappement": "One manifold per bank. The turbos soften the combustions, hence a voice some find too quiet."}),
}
