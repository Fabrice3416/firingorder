# Audi 2.5 TFSI inline-five (EA855 evo). Facts checked 13 Dec 2026 (Audi training documents and press kits; no Wikipedia).
# Not shown because unsourced: idle speed, fuel cut, turbo maker of the evo, carbon build-up on the 2009 engine.
# To re-check from time to time: the engine's future with Euro 7 (no official decision in Dec 2026).
TEMPLATE, SLUG = "vr38", "audi5"
FORBIDDEN = ["GT-R", "VR38", "Nissan", "vr38.html", 'data-v="v6"', "takumi", "R35", "NISMO"]
W = "https://web.archive.org/web/"
M = "https://www.audi-mediacenter.com/en/"
A = "https://www.audi.com/en/"
SSP = "https://static.nhtsa.gov/odi/tsbs/2017/MC-10127901-9999.pdf"
SSP9 = "https://www.vaglinks.com/Docs/SSP/VWUSA.COM_SSP_451_Audi%20TT-RS_2.5L_TFSI.pdf"
TT16 = M + "audi-tt-rs-coupe-and-tt-rs-roadster-the-sporty-vanguard-of-the-model-series-6673/engine-6677"
RS21 = M + "high-performance-redefined-audi-rs-3-sportback-and-rs-3-sedan-2021-14310/the-engine-legendary-five-cylinder-14313"
P21 = W + "20230609103736/https://www.audi-mediacenter.com/en/press-releases/25-tfsi-audis-most-powerful-series-five-cylinder-14229"
Y50 = A + "press-releases/50-years-of-the-audi-five-cylinder-16921"
Y40 = W + "20191115231656/https://www.audi-mediacenter.com/en/press-releases/40-years-of-audi-five-cylinder-engines-6616"
MUS = A + "media-releases/1-2-4-5-3-50-years-of-audi-five-cylinder-engines-new-special-exhibition-at-the-audi-museum-mobile-18195"
RAL = A + "sport/motorsport/motorsport-history/05-quattro-rallying/"
RAL5 = W + "20241113225734/https://www.audi-mediacenter.com/en/25-years-of-audi-quattro-2831/the-quattro-rally-cars-2868"
PP = A + "photos/detail/audi-sport-quattro-s1-e2-model-year-1987-37237"
AW = W + "20190921171943/https://www.audi-mediacenter.com/en/press-releases/ninth-victory-in-a-row-audi-25-tfsi-engine-named-engine-of-the-year-once-again-10299"
LAP = A + "press-releases/back-on-track-lap-record-for-audi-sport-in-the-compact-segment-16057"
LMS = A + "audi-rs-3-lms-2022-14824/the-audi-rs-3-lms-even-greater-customer-benefit-even-more-race-car-character-14827"
AMS = "https://www.auto-motor-und-sport.de/verkehr/rueckruf-audi-ttrs-software-soundeinstellungen-zulassung-kba/"
SA = "https://www.auto-motor-und-sport.de/test/audi-tt-rs-dauertest/"
CDT = "https://autos.yahoo.com/2018-audi-tt-rs-194500193.html"
CDR = "https://autos.yahoo.com/2017-audi-rs3-204000182.html"
CDM = "https://sports.yahoo.com/2022-audi-rs3-music-ears-070000958.html"
EVOT = "https://www.evo.co.uk/audi/tt-rs"
M1 = "https://www.motor1.com/news/771929/audi-explains-five-cylinder-engine-dying/"
CE = "https://www.carexpert.com.au/car-news/audis-iconic-five-cylinder-engine-could-be-spared-the-axe"
JAL = "https://jalopnik.com/2119469/audi-rs3-competition-limited-special-edition-reveal-details"
PAPERS = [("https://doi.org/10.4271/770112", "A Five-Cylinder Engine as an Economical, Smooth-Running Power Plant", "F. Hauk, W. Dommes (Audi NSU) · SAE 770112, 1977",
           "Le tout premier 5 cylindres essence d'Audi, expliqué par ses créateurs.", "Audi's very first petrol five-cylinder, explained by its creators."),
          ("https://doi.org/10.1007/bf03227009", "The new five-cylinder 2.5 L TFSI engine for the Audi TT RS", "A. Eiser, J. Böhme, M. Ganz, M. Marques · MTZ worldwide 71(5), 2010",
           "La version de 2009, avec son bloc en fonte spéciale.", "The 2009 version, with its special iron block."),
          ("https://doi.org/10.1007/s38313-017-0013-1", "The New 2.5-l Five-cylinder In-line TFSI Engine from Audi for the TT RS", "H. Müller, S. Dengler, J. Nutz, M. Füssel · MTZ worldwide 78(4), 2017",
           "La version en aluminium de 400 ch, celle de cette page.", "The 400 PS aluminium version, the one on this page."),
          ("https://doi.org/10.51202/9783181023044-41", "The new Audi 2.5l TFSI five cylinder engine for the new Audi TT RS", "S. Dengler, H. Meishner · Gießtechnik im Motorenbau, 2017",
           "Comment Audi a allégé ce moteur, vu du côté de la fonderie.", "How Audi made this engine lighter, seen from the foundry.")]

C = {
"fr": dict(
  engine="audi5", maker="Audi", name="2.5 TFSI", num="15", years="Audi · à partir de 2009", title="Audi 2.5 TFSI (RS 3, TT RS)",
  desc="Le 5 cylindres Audi 2.5 TFSI des RS 3 et TT RS éclaté pièce par pièce : 400 ch, un ordre d'allumage 1-2-4-5-3 et un son à part, hérité de la Quattro de rallye.",
  sub="5 cylindres en ligne · 2,5 L · turbo · double injection",
  intro="Le moteur des Audi RS 3 et TT RS. Cinq cylindres, un nombre impair que presque plus personne n'utilise, et un chant qu'on reconnaît tout de suite. C'est l'héritier des Audi Quattro qui ont gagné en rallye dans les années 1980.",
  spec_title="400 ch · TT RS 2016, RS 3 2017",
  specs=[("Architecture", "5 en ligne, 20 s."), ("Cylindrée", "2 480 cm³"), ("Alésage × course", "82,5 × 92,8 mm"), ("Compression", "10,0 : 1"), ("Puissance", "400 ch de 5 850 à 7 000 tr/min"),
         ("Couple", "480 N·m de 1 700 à 5 850 tr/min"), ("Pression du turbo", "1,35 bar"), ("Poids", "160 kg"), ("Ordre d'allumage", "1-2-4-5-3"), ("Consommation officielle", "8,2 L/100 km · TT RS 2016, cycle NEDC")],
  lab=[("Nombre de cylindres", "cyl", [("5", "5"), ("4", "4"), ("6", "6")]), ("Suralimentation", "turbo", [("moyen", "Turbo"), ("simple", "Plus gros turbo"), ("aucune", "Aucune")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 5 en ligne · ordre d'allumage 1-2-4-5-3 · turbo · échappement d'origine",
  note="Vue isométrique · Audi 2.5 TFSI d'origine (400 ch)", idle=(850, "850 tr/min", 6900),
  why_title="Pourquoi on le reconnaît les yeux fermés",
  why=[("Le rythme", "Une explosion tous les 144 degrés", "L'ordre 1-2-4-5-3 fait exploser tantôt deux cylindres voisins, tantôt deux cylindres éloignés. Ce va-et-vient donne un rythme qu'aucun 4 ou 6 cylindres n'a."),
       ("La place", "Plus noble qu'un 4, plus court qu'un 6", "Dans les années 1970, Audi voulait un moteur plus prestigieux qu'un 4 cylindres. Un 6 aurait pris trop de place et mis trop de poids à l'avant. Le 5 était le bon compromis."),
       ("Les titres", "Neuf années de suite", "De 2010 à 2018, il gagne chaque année sa catégorie aux International Engine of the Year.")],
  gripes=[("Trop bruyant pour la loi", "En 2022, l'autorité allemande a ordonné le rappel de TT RS construites de 2015 à 2018 : leur échappement faisait un bruit non autorisé. 1 677 voitures étaient concernées en Allemagne. La solution était une mise à jour gratuite du logiciel."),
          ("Puis trop étouffé", "Les filtres à particules ajoutés ensuite ont adouci sa voix. Le magazine sport auto parle d'un chat dans la gorge, tout en jugeant l'effet moins grave que prévu."),
          ("Le nez lourd", "Le moteur est placé en avant des roues avant. Car and Driver a mesuré près de 61 % du poids sur l'avant d'une TT RS. Evo rappelle la réputation des Audi sportives : elles tirent tout droit dans les virages."),
          ("La boîte", "Sport auto juge sa boîte à double embrayage maladroite dans les manœuvres."),
          ("Un avenir incertain", "En 2025, le patron d'Audi a dit que le 5 cylindres s'arrêterait probablement avec la norme Euro 7. En août 2026, celui d'Audi Sport répondait que l'étude était encore en cours.")],
  timeline=[("1976", "Audi présente son premier 5 cylindres essence dans l'Audi 100. Il arrive chez les clients en 1977."),
            ("1980", "L'Audi Quattro est dévoilée à Genève : 5 cylindres turbo, 200 ch et quatre roues motrices."),
            ("1981", "Michèle Mouton et Fabrizia Pons gagnent le rallye de San Remo. C'est la première victoire d'un équipage féminin en championnat du monde."),
            ("1984", "Stig Blomqvist est champion du monde des rallyes, un an après Hannu Mikkola. Audi gagne aussi le titre des marques."),
            ("1987", "Walter Röhrl gravit Pikes Peak, aux États-Unis, en 10 min 47 s 85, avec une Quattro de 598 ch."),
            ("1994", "L'Avant RS 2 arrive : un break de 315 ch."),
            ("1997", "Audi arrête ses 5 cylindres."),
            ("2009", "Retour avec la TT RS : 340 ch et un bloc en fonte spéciale."),
            ("2016", "Nouvelle version en aluminium, 400 ch. C'est le moteur de cette page."),
            ("2024", "Une RS 3 de présérie boucle le Nürburgring en 7 min 33 s 123, avec Frank Stippler au volant.")],
  sources=[(SSP, "Audi — cours de formation 2.5 TFSI evo (hébergé par la NHTSA)"), (SSP9, "Audi — cours sur la version 2009 (copie hébergée par un tiers)"), (TT16, "Audi — le moteur de la TT RS (2016)"), (RS21, "Audi — le moteur de la RS 3 (2021)"),
           (Y50, "Audi — 50 ans de 5 cylindres"), (Y40, "Audi — 40 ans de 5 cylindres (copie archivée)"), (MUS, "Audi — exposition du musée (2026)"), (RAL, "Audi — la Quattro en rallye"), (PP, "Audi — Pikes Peak 1987"), (AW, "Audi — neuvième prix de suite (copie archivée)"),
           (LAP, "Audi — le tour du Nürburgring (2024)"), (AMS, "auto motor und sport — le rappel pour bruit (allemand)"), (SA, "sport auto — essai longue durée TT RS (allemand)"), (CDT, "Car and Driver — essai TT RS"), (CDM, "Car and Driver — la RS 3 2022"), (EVOT, "Evo — la TT RS"),
           (M1, "Motor1 — le 5 cylindres et Euro 7 (2025)"), (CE, "CarExpert — l'avenir du moteur (2026)")],
  facts=[("Construit à la main, sans robots", "Le moteur est monté à Győr, en Hongrie, sur 21 postes de travail. Chaque moteur est testé à froid, puis à chaud.", Y50, "Audi — 50 ans de 5 cylindres"),
         ("Né pour une Volkswagen mexicaine", "Le 2,5 litres moderne vient d'un moteur produit par Volkswagen au Mexique pour la Jetta américaine. Audi l'a transformé en moteur de sport.", P21, "Audi — le 2.5 TFSI (copie archivée)"),
         ("88 mm, depuis 1976", "La distance entre deux cylindres voisins n'a pas changé depuis le premier 5 cylindres essence d'Audi.", MUS, "Audi — exposition du musée (2026)"),
         ("Un vilebrequin percé", "Sur la version de 2016, le vilebrequin est creusé de l'intérieur et le haut du carter d'huile est en magnésium. Le moteur entier perd 26 kg, selon Audi.", TT16, "Audi — le moteur de la TT RS (2016)"),
         ("Un air de V10", "Car and Driver trouve que sa voix rappelle le V10 de l'Audi R8. C'est logique : un V10, c'est deux rangées de cinq cylindres.", CDR, "Car and Driver — essai RS 3"),
         ("Son ordre d'allumage dans les phares", "Sur la RS 3 Competition Limited de 2026, les phares s'allument dans l'ordre 1-2-4-5-3 quand on déverrouille la voiture.", JAL, "Jalopnik — la RS 3 Competition Limited"),
         ("La RS 3 de course n'a pas ce moteur", "La RS 3 LMS de compétition roule avec un 4 cylindres de 2 litres, presque de série.", LMS, "Audi — la RS 3 LMS"),
         ("Le radiateur dans le coffre", "Sur la Quattro S1 E2 de rallye, le radiateur et l'alternateur sont à l'arrière, pour compenser le poids du moteur à l'avant.", RAL5, "Audi — les Quattro de rallye (copie archivée)"),
         ("Deux injections", "Depuis 2016, l'essence arrive à la fois directement dans les cylindres et dans l'admission, selon le besoin.", SSP, "Audi — cours de formation 2.5 TFSI evo (hébergé par la NHTSA)")],
  papers_lead="Quatre articles, du premier 5 cylindres de 1977 à la version en aluminium. Titres en anglais, textes payants.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Cinq combustions tous les deux tours, une tous les 144 degrés : un chant grave et syncopé, entre le 4 et le 6 cylindres.",
         "admission": "Un seul papillon, et un turbo qui avale une bonne partie du bruit d'aspiration.",
         "distribution": "Deux arbres à cames entraînés par chaîne, du côté de la boîte de vitesses, et 20 soupapes.",
         "turbos": "Un seul turbo, qui pousse dès 1 700 tr/min. On entend son sifflement monter, puis le souffle quand on lève le pied.",
         "echappement": "Les tubes du collecteur n'ont pas tous la même longueur, ce qui renforce le rythme du 5 cylindres."}),
"en": dict(
  engine="audi5", maker="Audi", name="2.5 TFSI", num="15", years="Audi · from 2009", title="Audi 2.5 TFSI (RS 3, TT RS)",
  desc="The Audi RS 3 and TT RS's 2.5 TFSI five-cylinder exploded piece by piece: 400 PS, a 1-2-4-5-3 firing order and a sound of its own, inherited from the quattro rally car.",
  sub="Inline-5 · 2.5 L · turbo · dual injection",
  intro="The engine of the Audi RS 3 and TT RS. Five cylinders, an odd number hardly anyone uses any more, and a song you recognize at once. It is the heir of the Audi quattros that won rallies in the 1980s.",
  spec_title="400 PS · 2016 TT RS, 2017 RS 3",
  specs=[("Layout", "Inline-5, 20 v."), ("Displacement", "2,480 cc"), ("Bore × stroke", "82.5 × 92.8 mm"), ("Compression", "10.0 : 1"), ("Power", "400 PS (394 hp) from 5,850 to 7,000 rpm"),
         ("Torque", "480 N·m from 1,700 to 5,850 rpm"), ("Boost pressure", "1.35 bar"), ("Weight", "160 kg"), ("Firing order", "1-2-4-5-3"), ("Official fuel use", "8.2 L/100 km · 2016 TT RS, NEDC cycle")],
  lab=[("Number of cylinders", "cyl", [("5", "5"), ("4", "4"), ("6", "6")]), ("Forced induction", "turbo", [("moyen", "Turbo"), ("simple", "Bigger turbo"), ("aucune", "None")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: inline-5 · firing order 1-2-4-5-3 · turbo · stock exhaust",
  note="Isometric view · Stock Audi 2.5 TFSI (400 PS)", idle=(850, "850 rpm", 6900),
  why_title="Why you know it with your eyes closed",
  why=[("The rhythm", "One combustion every 144 degrees", "The 1-2-4-5-3 order fires neighbouring cylinders, then distant ones, in turn. That back-and-forth makes a rhythm no four or six has."),
       ("The space", "Nobler than a four, shorter than a six", "In the 1970s Audi wanted an engine with more prestige than a four-cylinder. A six would have taken too much room and put too much weight at the front. Five was the right compromise."),
       ("The titles", "Nine years in a row", "From 2010 to 2018 it won its class every year at the International Engine of the Year awards.")],
  gripes=[("Too loud for the law", "In 2022 the German authority ordered a recall of TT RS cars built from 2015 to 2018: their exhaust made an unauthorized level of noise. 1,677 cars were affected in Germany. The fix was a free software update."),
          ("Then too muffled", "The particle filters added later softened its voice. The magazine sport auto says it has a frog in its throat, but found the effect less serious than feared."),
          ("A heavy nose", "The engine sits ahead of the front wheels. Car and Driver measured nearly 61% of a TT RS's weight on the front. Evo recalls the reputation of fast Audis: they push straight on in corners."),
          ("The gearbox", "Sport auto finds its double-clutch gearbox clumsy when parking."),
          ("An uncertain future", "In 2025 Audi's boss said the five-cylinder would probably end with the Euro 7 standard. In August 2026 the head of Audi Sport answered that they were still evaluating.")],
  timeline=[("1976", "Audi presents its first petrol five-cylinder in the Audi 100. Customers get it in 1977."),
            ("1980", "The Audi quattro is unveiled in Geneva: turbo five-cylinder, 200 PS and four-wheel drive."),
            ("1981", "Michèle Mouton and Fabrizia Pons win the San Remo rally. It is the first world championship win by an all-female crew."),
            ("1984", "Stig Blomqvist is world rally champion, a year after Hannu Mikkola. Audi also wins the manufacturers' title."),
            ("1987", "Walter Röhrl climbs Pikes Peak, in the US, in 10 min 47.85 s with a 598 PS quattro."),
            ("1994", "The Avant RS 2 arrives: an estate car with 315 PS."),
            ("1997", "Audi stops making five-cylinders."),
            ("2009", "The five returns with the TT RS: 340 PS and a special cast-iron block."),
            ("2016", "A new aluminium version with 400 PS. It is the engine on this page."),
            ("2024", "A pre-production RS 3 laps the Nürburgring in 7 min 33.123 s, with Frank Stippler at the wheel.")],
  sources=[(SSP, "Audi — 2.5 TFSI evo training document (hosted by NHTSA)"), (SSP9, "Audi — training document, 2009 version (third-party copy)"), (TT16, "Audi — the TT RS engine (2016)"), (RS21, "Audi — the RS 3 engine (2021)"),
           (Y50, "Audi — 50 years of five-cylinders"), (Y40, "Audi — 40 years of five-cylinders (archived copy)"), (MUS, "Audi — museum exhibition (2026)"), (RAL, "Audi — the quattro in rallying"), (PP, "Audi — Pikes Peak 1987"), (AW, "Audi — ninth award in a row (archived copy)"),
           (LAP, "Audi — the Nürburgring lap (2024)"), (AMS, "auto motor und sport — the noise recall (German)"), (SA, "sport auto — TT RS long-term test (German)"), (CDT, "Car and Driver — TT RS test"), (CDM, "Car and Driver — the 2022 RS 3"), (EVOT, "Evo — the TT RS"),
           (M1, "Motor1 — the five-cylinder and Euro 7 (2025)"), (CE, "CarExpert — the engine's future (2026)")],
  facts=[("Built by hand, with no robots", "The engine is assembled in Győr, Hungary, at 21 workstations. Each one is tested cold, then hot.", Y50, "Audi — 50 years of five-cylinders"),
         ("Born for a Mexican Volkswagen", "The modern 2.5-liter comes from an engine made by Volkswagen in Mexico for the American Jetta. Audi turned it into a sports engine.", P21, "Audi — the 2.5 TFSI (archived copy)"),
         ("88 mm, since 1976", "The distance between two neighbouring cylinders hasn't changed since Audi's first petrol five-cylinder.", MUS, "Audi — museum exhibition (2026)"),
         ("A hollow crankshaft", "On the 2016 version the crankshaft is bored hollow and the upper part of the oil pan is magnesium. The whole engine loses 26 kg, according to Audi.", TT16, "Audi — the TT RS engine (2016)"),
         ("A hint of V10", "Car and Driver finds that its voice recalls the Audi R8's V10. That makes sense: a V10 is two rows of five cylinders.", CDR, "Car and Driver — RS 3 test"),
         ("Its firing order in the headlights", "On the 2026 RS 3 Competition Limited, the headlights come on in the order 1-2-4-5-3 when the car is unlocked.", JAL, "Jalopnik — the RS 3 Competition Limited"),
         ("The racing RS 3 doesn't have this engine", "The RS 3 LMS race car runs on a 2-liter four-cylinder that is almost standard.", LMS, "Audi — the RS 3 LMS"),
         ("The radiator in the trunk", "On the quattro S1 E2 rally car, the radiator and the alternator are at the rear, to make up for the weight of the engine at the front.", RAL5, "Audi — the quattro rally cars (archived copy)"),
         ("Two injections", "Since 2016 the fuel arrives both directly in the cylinders and in the intake, depending on what is needed.", SSP, "Audi — 2.5 TFSI evo training document (hosted by NHTSA)")],
  papers_lead="Four papers, from the first five-cylinder of 1977 to the aluminium version. All paywalled.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Five combustions every two turns, one every 144 degrees: a deep, off-beat song, between a four and a six.",
         "admission": "A single throttle, and a turbo that swallows much of the intake noise.",
         "distribution": "Two camshafts driven by chain, on the gearbox side, and 20 valves.",
         "turbos": "A single turbo that pushes from 1,700 rpm. You hear its whistle rise, then the rush of air when you lift off.",
         "echappement": "The manifold's pipes are not all the same length, which strengthens the five-cylinder rhythm."}),
}
# The 7,000 rpm redline of the rev counter comes from Car and Driver only (CDM).
