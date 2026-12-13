# Lexus LFA V10 (1LR-GUE). Facts checked 13 Dec 2026 (Lexus, Toyota, Yamaha documents; no Wikipedia).
TEMPLATE, SLUG = "f136", "lfa"
FORBIDDEN = ["458 Italia d'origine", "F430", "Speciale", "f136.html", "Maranello", 'data-v="v8f"', "488 GTB"]
DOS = "https://prensa.lexusauto.es/wp-content/uploads/2009/10/Dossier%20Lexus_LFA%20ingles.pdf"
TMC = "https://global.toyota/en/detail/308263"
YTR = "https://global.yamaha-motor.com/jp/profile/technical/thesis/pdf/browse/47gr05.pdf"
YM = "https://global.yamaha-motor.com/showroom/cp/collection/am_lfa/"
YC = "https://archive.yamaha.com/en/news_release/2009/20091021.html"
TT = "https://toyotatimes.jp/en/series/sound/004_1.html"
MF = "https://motor-fan.jp/article/15180/"
SANGO = "https://response.jp/article/2015/05/22/251771.html"
EVO = "https://www.evo.co.uk/lexus/lfa/lexus-lfa-review"
PH = "https://www.pistonheads.com/news/ph-buying-guides/lfa/44444"
M1 = "https://www.motor1.com/news/675455/lexus-lfa-sold-as-new/"
END = "https://global.toyota/en/detail/95770"
RING = "https://global.toyota/en/detail/497922"
R10 = "https://toyotagazooracing.com/archive/gr/detail/7584581"
R12 = "https://global.toyota/en/detail/150083"
R14 = "https://global.toyota/en/detail/3251023"
EPA = "https://web.archive.org/web/2013/http://www.fueleconomy.gov/feg/noframes/31089.shtml"
PAPERS = [("https://doi.org/10.4271/2011-01-2024", "New TOYOTA 4.8L V10 Petrol High Performance Engine for Lexus LFA", "T. Okamoto, H. Kawamura, K. Tsukamoto et al. (Toyota), H. Maruyama (Yamaha Motor) · SAE 2011-01-2024, 2011",
           "Le moteur présenté par ses ingénieurs : vivacité, son et respect des normes antipollution.", "The engine presented by its engineers: response, sound and meeting emission rules."),
          (YTR, "Special manufacturing system for LEXUS LFA super sport 1LR-GUE engine", "K. Suzuki, Y. Okada, J. Ando et al. (Yamaha Motor) · Yamaha Motor Technical Review n° 47, 2011 (japonais / Japanese)",
           "Comment chaque moteur était usiné puis monté à la main par une seule personne. En accès libre.", "How each engine was machined, then hand-built by one person. Free to read."),
          ("https://doi.org/10.4271/2011-01-1427", "New Drivetrain for Toyota's Flagship Lexus LFA Sports Car", "M. Kobayashi et al. (Toyota) · SAE 2011-01-1427, 2011",
           "La transmission de la LFA, conçue autour de ce moteur.", "The LFA's drivetrain, designed around this engine."),
          ("https://doi.org/10.4271/2011-28-0103", "Development of New AMT Shift Speed Control System for Lexus LFA", "Shimizu, Inoue, Miyazaki · SAE 2011-28-0103, 2011",
           "Le réglage de la vitesse de passage des rapports de sa boîte robotisée.", "How fast its automated gearbox changes gear, and how that is controlled.")]

C = {
"fr": dict(
  engine="lfa", maker="Lexus", name="1LR-GUE", num="12", years="Lexus · 2010 – 2012", title="Lexus LFA V10 (1LR-GUE)",
  desc="Le V10 de la Lexus LFA éclaté pièce par pièce : 560 ch, 9 000 tr/min, dix papillons et un son travaillé avec les fabricants d'instruments Yamaha.",
  sub="V10 à 72° · 4,8 L · atmosphérique · carter sec",
  intro="Le V10 de la Lexus LFA, développé avec Yamaha et produit pour 500 voitures seulement. Il grimpe si vite dans les tours qu'un compte-tours à aiguille ne pouvait pas le suivre, selon Lexus. Son admission a été accordée par les spécialistes du son de Yamaha, le fabricant d'instruments de musique. Le premier 10 cylindres du site.",
  spec_title="1LR-GUE · Lexus LFA",
  specs=[("Architecture", "V10 à 72°, 40 s."), ("Cylindrée", "4 805 cm³"), ("Alésage × course", "88 × 79 mm"), ("Compression", "12,0 : 1"), ("Puissance", "560 ch à 8 700 tr/min"),
         ("Couple", "480 N·m vers 7 000 tr/min"), ("Zone rouge", "9 000 tr/min"), ("Consommation officielle", "19,6 L/100 km (12 mpg) · LFA 2012, EPA")],
  lab=[("Architecture", "cyl", [("10", "V10"), ("8", "V8")]), ("Suralimentation", "turbo", [("aucune", "Aucune"), ("bi", "Biturbo")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : V10 · ordre d'allumage une explosion tous les cinquièmes de tour · atmosphérique · échappement d'origine",
  note="Vue isométrique · Lexus 1LR-GUE d'origine (LFA)", idle=(850, "850 tr/min", 8500),
  why_title="Pourquoi on parle surtout de son cri",
  why=[("La vivacité", "0,6 seconde", "C'est le temps annoncé par Lexus pour passer du ralenti à 9 000 tr/min. D'où le compte-tours numérique : une aiguille n'aurait pas pu suivre."),
       ("Le son", "Accordé comme un instrument", "Dix cylindres qui explosent à intervalles réguliers donnent une note haute et pure. Yamaha, le fabricant d'instruments, a réglé l'admission pour l'amener jusque dans l'habitacle, sans aucun haut-parleur."),
       ("La taille", "Dix cylindres dans la place de huit", "Lexus le dit « aussi compact qu'un V8 classique et aussi léger qu'un V6 ». Bielles et soupapes sont en titane, 40 % plus légères que les mêmes pièces en métal ferreux.")],
  gripes=[("Son prix", "Environ 375 000 dollars à sa sortie. Au Royaume-Uni, c'était deux fois plus qu'une Ferrari 458 Italia, note PistonHeads."),
          ("Une boîte qui ne suit pas", "Le moteur change si vite de régime que Lexus a préféré un seul embrayage, très léger, à une boîte à double embrayage. Résultat : des passages hésitants ou brutaux, selon Evo et PistonHeads."),
          ("Des ventes difficiles", "Motor1 parle d'échec commercial : aux États-Unis, trois LFA « neuves » se vendaient encore en 2019, sept ans après la fin de la production."),
          ("Assoiffé", "12 mpg en moyenne, soit 19,6 L/100 km en cycle américain, avec la taxe sur les voitures gourmandes."),
          ("Moins puissant que d'autres", "Le V10 de la Porsche Carrera GT, sortie six ans plus tôt, était déjà plus puissant, rappelle Evo.")],
  timeline=[("2000", "Le projet commence comme un simple programme de recherche de Toyota. Un V8 et un V12 sont étudiés, puis écartés."),
            ("2005", "Un premier concept, la LF-A, est présenté au salon de Detroit."),
            ("2008", "La voiture court les 24 Heures du Nürburgring avant même d'être en vente."),
            ("2009", "La LFA de série est dévoilée à Tokyo en octobre."),
            ("2010", "En mai, première victoire de catégorie au Nürburgring. En juin, Hiromu Naruse, le maître essayeur de Toyota qui avait mis la voiture au point, meurt dans un accident de la route. La production commence en décembre."),
            ("2011", "Une LFA Nürburgring Package, portée à 571 ch, boucle le grand circuit en 7 min 14 s 64."),
            ("2012", "Nouvelle victoire de catégorie. La 500e et dernière LFA est terminée le 14 décembre."),
            ("2014", "Deux victoires de catégorie le même jour aux 24 Heures du Nürburgring.")],
  sources=[(DOS, "Lexus — dossier de presse LFA (2009)"), (TMC, "Toyota — lancement de la LFA (2009)"), (YM, "Yamaha Motor — le moteur 1LR-GUE"), (YC, "Yamaha — la conception acoustique (2009)"),
           (TT, "Toyota Times — les sons du V10"), (MF, "Motor-Fan — entretien avec le concepteur (japonais)"), (END, "Toyota — fin de production (2012)"), (RING, "Toyota — le tour du Nürburgring (2011)"),
           (R10, "Toyota Gazoo Racing — les courses 2008-2010"), (R12, "Toyota — 24 Heures du Nürburgring 2012"), (R14, "Toyota — 24 Heures du Nürburgring 2014"), (EVO, "Evo — essai de la LFA"),
           (PH, "PistonHeads — guide d'achat LFA"), (M1, "Motor1 — les LFA invendues"), (EPA, "EPA — LFA 2012 (copie archivée)")],
  facts=[("Dessiné comme une guitare", "Le réservoir d'air de l'admission porte des nervures calculées avec la méthode qui sert à placer les barres sous la table d'une guitare acoustique.", MF, "Motor-Fan — entretien avec le concepteur (japonais)"),
         ("La note exacte", "À 3 000 tr/min, le son du moteur se construit autour de 250 Hz ; à 6 000 tr/min, autour de 500 Hz : une octave plus haut. C'est la fréquence de ses explosions.", YC, "Yamaha — la conception acoustique (2009)"),
         ("Aucun haut-parleur", "Des conduits amènent le son de l'admission jusqu'à l'habitacle. Yamaha précise qu'aucun traitement électronique n'est utilisé.", YC, "Yamaha — la conception acoustique (2009)"),
         ("L'échappement, c'est Sango", "On attribue souvent tout le son de la LFA à Yamaha. Mais la voix de l'échappement a été réglée par Sango, le fabricant du silencieux.", SANGO, "Response — entretien avec Sango (japonais)"),
         ("Un silencieux à deux voix", "Jusqu'à 3 000 tr/min, une vanne fait passer les gaz par plusieurs chambres, pour rester discret. Au-dessus, elle s'ouvre et libère le son.", DOS, "Lexus — dossier de presse LFA (2009)"),
         ("Pourquoi 72 degrés", "Avec cet angle entre les deux rangées, les dix explosions tombent à intervalles réguliers. Les simulations d'un V10 à 90 degrés, irrégulier, ne donnaient pas le son voulu.", TT, "Toyota Times — les sons du V10"),
         ("Une personne, trois jours", "Chaque moteur était monté à la main par une seule personne, en trois jours, dans l'usine Yamaha d'Iwata, au Japon.", YTR, "Yamaha Motor Technical Review n° 47 (japonais)"),
         ("Signé", "Une plaque en aluminium posée sur le moteur porte le nom de la personne qui l'a monté.", YM, "Yamaha Motor — le moteur 1LR-GUE"),
         ("« Le rugissement d'un ange »", "L'expression est restée pour décrire son cri. La presse l'attribue à l'ingénieur en chef de la voiture, Haruhiko Tanahashi.", PH, "PistonHeads — guide d'achat LFA")],
  papers_lead="Deux articles portent sur ce moteur, deux sur la transmission de la voiture. Titres en langue originale ; ceux de la SAE sont payants.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Dix combustions tous les deux tours, à intervalles parfaitement réguliers : si rapprochées qu'elles se fondent en une note haute et pure.",
         "admission": "Dix papillons, un par cylindre, et un réservoir d'air dessiné comme un instrument : c'est la voix qu'on entend dans la voiture.",
         "distribution": "Quatre arbres à cames, entraînés par des pignons puis des chaînes, et 40 soupapes en titane.",
         "turbos": "Aucun : la LFA est atmosphérique. Le biturbo de « Modifier le moteur » est une expérience, pas une version qui a existé.",
         "echappement": "Cinq tubes de longueur égale par rangée, réunis en un seul, puis un silencieux en titane à vanne."}),
"en": dict(
  engine="lfa", maker="Lexus", name="1LR-GUE", num="12", years="Lexus · 2010 – 2012", title="Lexus LFA V10 (1LR-GUE)",
  desc="The Lexus LFA's V10 exploded piece by piece: 560 PS, 9,000 rpm, ten throttles and a sound worked on with instrument maker Yamaha.",
  sub="72° V10 · 4.8 L · naturally aspirated · dry sump",
  intro="The Lexus LFA's V10, developed with Yamaha and built for only 500 cars. It climbs through the revs so fast that a needle rev counter couldn't keep up, according to Lexus. Its intake was tuned by the sound specialists of Yamaha, the musical instrument maker. The site's first ten-cylinder.",
  spec_title="1LR-GUE · Lexus LFA",
  specs=[("Layout", "72° V10, 40 v."), ("Displacement", "4,805 cc"), ("Bore × stroke", "88 × 79 mm"), ("Compression", "12.0 : 1"), ("Power", "560 PS (552 hp) at 8,700 rpm"),
         ("Torque", "480 N·m near 7,000 rpm"), ("Redline", "9,000 rpm"), ("Official fuel use", "19.6 L/100 km (12 mpg) · 2012 LFA, EPA")],
  lab=[("Layout", "cyl", [("10", "V10"), ("8", "V8")]), ("Forced induction", "turbo", [("aucune", "None"), ("bi", "Twin-turbo")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: V10 · firing order one combustion every fifth of a turn · naturally aspirated · stock exhaust",
  note="Isometric view · Stock Lexus 1LR-GUE (LFA)", idle=(850, "850 rpm", 8500),
  why_title="Why people mostly talk about its scream",
  why=[("Response", "0.6 seconds", "That's the time Lexus quotes from idle to 9,000 rpm. Hence the digital rev counter: a needle couldn't have kept up."),
       ("The sound", "Tuned like an instrument", "Ten cylinders firing at even intervals make a high, pure note. Yamaha, the instrument maker, tuned the intake to carry it into the cabin, with no loudspeaker at all."),
       ("Size", "Ten cylinders in the space of eight", "Lexus calls it \"as small as a traditional V8 engine and as light as a conventional V6\". Rods and valves are titanium, 40% lighter than the same parts in iron.")],
  gripes=[("The price", "About $375,000 when new. In the UK it cost twice as much as a Ferrari 458 Italia, PistonHeads notes."),
          ("A gearbox that can't keep up", "The engine changes speed so fast that Lexus chose one very light clutch over a double-clutch gearbox. The result: hesitant or jolting shifts, according to Evo and PistonHeads."),
          ("Slow sales", "Motor1 calls it a commercial flop: in the US, three \"new\" LFAs were still sold in 2019, seven years after production ended."),
          ("Thirsty", "12 mpg combined, or 19.6 L/100 km on the US cycle, plus the gas-guzzler tax."),
          ("Less powerful than others", "The V10 in the Porsche Carrera GT, launched six years earlier, already made more power, Evo points out.")],
  timeline=[("2000", "The project starts as a simple Toyota research programme. A V8 and a V12 are studied, then ruled out."),
            ("2005", "A first concept, the LF-A, is shown at the Detroit motor show."),
            ("2008", "The car races in the Nürburgring 24 Hours before it is even on sale."),
            ("2009", "The production LFA is unveiled in Tokyo in October."),
            ("2010", "In May, a first class win at the Nürburgring. In June, Hiromu Naruse, the Toyota master test driver who had developed the car, dies in a road accident. Production starts in December."),
            ("2011", "An LFA Nürburgring Package, raised to 571 PS, laps the long circuit in 7 min 14.64 s."),
            ("2012", "Another class win. The 500th and last LFA is finished on December 14."),
            ("2014", "Two class wins on the same day at the Nürburgring 24 Hours.")],
  sources=[(DOS, "Lexus — LFA press dossier (2009)"), (TMC, "Toyota — LFA launch (2009)"), (YM, "Yamaha Motor — the 1LR-GUE engine"), (YC, "Yamaha — acoustic design (2009)"),
           (TT, "Toyota Times — the V10's sounds"), (MF, "Motor-Fan — interview with the designer (Japanese)"), (END, "Toyota — end of production (2012)"), (RING, "Toyota — the Nürburgring lap (2011)"),
           (R10, "Toyota Gazoo Racing — the 2008-2010 races"), (R12, "Toyota — 2012 Nürburgring 24 Hours"), (R14, "Toyota — 2014 Nürburgring 24 Hours"), (EVO, "Evo — LFA review"),
           (PH, "PistonHeads — LFA buying guide"), (M1, "Motor1 — the unsold LFAs"), (EPA, "EPA — 2012 LFA (archived copy)")],
  facts=[("Designed like a guitar", "The intake's air chamber has ribs worked out with the method used to place the braces under an acoustic guitar's top.", MF, "Motor-Fan — interview with the designer (Japanese)"),
         ("The exact note", "At 3,000 rpm the engine's sound is built around 250 Hz; at 6,000 rpm, around 500 Hz: one octave higher. That is how often its cylinders fire.", YC, "Yamaha — acoustic design (2009)"),
         ("No loudspeaker", "Ducts carry the intake sound into the cabin. Yamaha states that no electronic processing is used.", YC, "Yamaha — acoustic design (2009)"),
         ("The exhaust is Sango's", "The LFA's whole sound is often credited to Yamaha. But the exhaust note was tuned by Sango, the company that made the muffler.", SANGO, "Response — interview with Sango (Japanese)"),
         ("A muffler with two voices", "Up to 3,000 rpm a valve sends the gases through several chambers, to stay discreet. Above that it opens and lets the sound out.", DOS, "Lexus — LFA press dossier (2009)"),
         ("Why 72 degrees", "With that angle between the two banks, the ten combustions fall at even intervals. Simulations of an uneven 90-degree V10 didn't give the sound they wanted.", TT, "Toyota Times — the V10's sounds"),
         ("One person, three days", "Each engine was hand-built by a single person, in three days, at Yamaha's Iwata plant in Japan.", YTR, "Yamaha Motor Technical Review no. 47 (Japanese)"),
         ("Signed", "An aluminium plate on the engine bears the name of the person who built it.", YM, "Yamaha Motor — the 1LR-GUE engine"),
         ("\"The roar of an angel\"", "The phrase has stuck to describe its scream. The press credits it to the car's chief engineer, Haruhiko Tanahashi.", PH, "PistonHeads — LFA buying guide")],
  papers_lead="Two papers are about this engine, two about the car's transmission. The SAE ones are paywalled.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Ten combustions every two turns, perfectly evenly spaced: so close together that they melt into one high, pure note.",
         "admission": "Ten throttles, one per cylinder, and an air chamber designed like an instrument: this is the voice you hear inside the car.",
         "distribution": "Four camshafts, driven by gears then chains, and 40 titanium valves.",
         "turbos": "None: the LFA is naturally aspirated. The twin-turbo in \"Modify the engine\" is an experiment, not a version that existed.",
         "echappement": "Five equal-length pipes per bank, joined into one, then a titanium muffler with a valve."}),
}
