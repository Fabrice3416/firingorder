# Volkswagen air-cooled flat-four (Beetle, Type 1). Facts checked 15 Dec 2026 (VW Newsroom model pages, VW Group chronicle, VW de Mexico,
# Porsche Newsroom, period VW owner's and workshop manuals on archive.org; no Wikipedia).
# Firing order 1-4-3-2: eight VW documents. Idle 500-550 rpm: 1961-65 workshop manual (1200 34 PS).
# Not shown because unsourced: redline (the dial's red zone is approximate), "Reimspiess designed it", cylinder 3 dropping valves, CO deaths.
# Traps: DIN 70030 is a steady-speed figure (3/4 of top speed), not a mixed cycle. VW's 2003 page gives a wrong 1500 bore (Type 3).
TEMPLATE, SLUG = "ej20", "beetle"
FORBIDDEN = ["Subaru", "EJ20", "Impreza", "WRX", "ej20.html", "STI", "McRae"]
VWN = "https://www.volkswagen-newsroom.com/en/"
N1200 = VWN + "beetle-kaefer-12001200l-1954197319731985-19584"
E1200 = VWN + "engine-versions-beetle-kaefer-12001200l-profile-19586"
N1100 = VWN + "beetle-kaefer-1100-19451953-19568"
N1302 = VWN + "beetle-kaefer-1302-19701972-19593"
N1303 = VWN + "beetle-kaefer-1303-19721975-19596"
N1600 = VWN + "beetle-kaefer-16001600i-19702003-19603"
ENG = VWN + "the-volkswagen-beetle-a-success-story-2341/vw-beetle-through-the-years-2361"
MIR = VWN + "the-volkswagen-beetle-a-success-story-2341/vw-beetle-the-real-miracle-2356"
CH = "https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/"
CH45 = CH + "1945-to-1949-the-work-of-the-british-17355"
CH61 = CH + "1961-to-1972-boom-and-crisis-in-the-one-product-business-17357"
CH73 = CH + "1973-to-1981-the-shift-to-models-with-water-cooled-engines-17358"
CH92 = CH + "1992-to-2015-globalisation-of-the-mobility-group-17360"
CH34 = CH + "1934-to-1937-the-german-peoples-car-as-a-communal-project-of-the-german-automotive-industry-17353"
VWMX = "https://www.vw.com.mx/idhub/content/dam/onehub_pkw/importers/mx/70-aniversario/descargables/historia-vw-sedan-2018.pdf"
P367 = "https://newsroom.porsche.com/en_AU/2020/history/porsche-klassik-367-gmuend-models-20224.html"
AO = "https://archive.org/details/"
WM55 = AO + "1952-57-volkswagen-passenger-cars-workshop-manual"
WM61 = AO + "volkswagen-1200-workshop-manual-1961-1965-types-11-14-15-by-inc.-volkswagen-of-america-z-lib.org"
OM62 = AO + "1962-volkswagen-beetle-owners-manual-english"
OM68 = AO + "1968-volkswagen-beetle-owners-manual-english"
BA74 = AO + "1974-super-beetle-owners-manual-german"
BR68 = AO + "ProspektVWLesNouvellesCoccinelles1968Francja"
HAGUK = "https://www.hagerty.co.uk/articles/buying-guide-volkswagen-beetle-1938-2003/"
HAGUS = "https://www.hagerty.com/media/buying-and-selling/your-handy-1949-79-volkswagen-beetle-buyers-guide/"
CAR = "https://www.carmagazine.co.uk/car-reviews/used-cars/volkswagen-beetle-buying-guide/"
SCCA = "https://scca.com/pages/hubert-brundage"
PAPERS = [("https://doi.org/10.4271/530018", "The Volkswagen Air-Cooled Engine", "L. G. Boehner · SAE 530018, 1953",
           "Le moteur présenté aux ingénieurs américains en 1953. Payant.", "The engine presented to American engineers in 1953. Paywalled."),
          ("https://doi.org/10.4271/680192", "Exhaust Emission Control by Fuel Injection: The VW 1600 with Electronically Controlled Fuel Injection System", "W. Buttgereit, C. H. Voges, C. Schilter (Volkswagenwerk) · SAE 680192, 1968",
           "L'injection électronique sur le 1600 refroidi par air de la VW Type 3, une cousine de la Coccinelle. Résumé gratuit.", "Electronic injection on the air-cooled 1600 of the VW Type 3, a cousin of the Beetle. Free abstract."),
          ("https://doi.org/10.4271/741173", "The Volkswagen PCI Stratified Charge Concept – Results from the 1.6 Liter Air Cooled Engine", "W. R. Brandstetter et al. (Volkswagenwerk) · SAE 741173, 1974",
           "Un essai de combustion moins polluante sur le 1,6 litre refroidi par air. Résumé gratuit.", "A cleaner combustion experiment on the air-cooled 1.6 liter. Free abstract."),
          ("https://doi.org/10.4159/9780674075733", "The People's Car: A Global History of the Volkswagen Beetle", "B. Rieger · Harvard University Press, 2013",
           "L'histoire de la voiture, de ses débuts sous le nazisme au Mexique. Livre universitaire, payant.", "The car's history, from its Nazi-era beginnings to Mexico. Academic book, paywalled.")]
SC, SE = " (document VW d'époque, scan)", " (period VW document, scan)"

C = {
"fr": dict(
  engine="beetle", maker="Volkswagen", name="Coccinelle", num="21", years="Volkswagen · 1938 – 2003", title="Volkswagen Coccinelle (moteur refroidi par air)",
  desc="Le 4 cylindres à plat refroidi par air de la Volkswagen Coccinelle éclaté pièce par pièce : pas d'eau, une turbine, 21,5 millions de voitures. Ses forces, ses défauts et son son.",
  sub="4 à plat · 1,2 L · refroidi par air · arbre à cames central",
  intro="Le moteur de la Coccinelle : quatre cylindres couchés à plat, à l'arrière de la voiture, et pas une goutte d'eau. Une grosse turbine souffle l'air sur des cylindres à ailettes. Il a équipé 21,5 millions de Coccinelles, de 1945 à 2003, mais aussi le Combi, la première Porsche et des milliers de buggys.",
  spec_title="34 ch · Coccinelle 1200 (1961)",
  specs=[("Architecture", "4 à plat, 8 s., refroidi par air"), ("Cylindrée", "1 192 cm³"), ("Alésage × course", "77 × 64 mm"), ("Compression", "7,0 : 1"), ("Puissance", "34 ch à 3 600 tr/min"),
         ("Couple", "82 N·m à 2 000 tr/min"), ("Ralenti", "500 à 550 tr/min"), ("Ordre d'allumage", "1-4-3-2"), ("Consommation officielle", "7,5 L/100 km · norme DIN 70030, à 86 km/h constants")],
  lab=[("Refroidissement", "cyl", [("b4a", "Par air"), ("b4e", "Par eau")]), ("Suralimentation", "turbo", [("aucune", "Aucune"), ("simple", "Turbo")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 4 à plat refroidi par air · ordre d'allumage 1-4-3-2 · atmosphérique · échappement d'origine",
  note="Vue 3D · moteur de Coccinelle 1200 d'origine", idle=(550, "550 tr/min", 3600),
  why_title="Pourquoi il a duré 65 ans",
  why=[("La simplicité", "Pas d'eau, pas de radiateur", "Pas de liquide qui gèle, qui bout ou qui fuit. Un seul arbre à cames, 2,5 litres d'huile, et des pièces qui se changent avec peu d'outils."),
       ("La résistance", "À fond toute la journée", "Volkswagen donnait la même vitesse de pointe et de croisière : 115 km/h. Le manuel de 1965 autorisait la pleine vitesse dès le premier jour."),
       ("Le partage", "Un moteur pour tout", "Le Combi, la Karmann Ghia, la première Porsche, les buggys, la Formule Vee de course et même de petits avions l'ont utilisé.")],
  gripes=[("Peu puissant", "34 ch pour la 1200, et 46 ch pour la dernière Mexicaine, « 21 ch de plus seulement qu'à ses débuts », reconnaît Volkswagen. La 1200 mettait 35 secondes pour atteindre 100 km/h."),
          ("La courroie, c'est le refroidissement", "Une seule courroie entraîne la turbine et la dynamo. « Quand elle casse, le refroidissement s'arrête », prévient le manuel de 1968."),
          ("Le chauffage qui sent", "L'air chaud du chauffage passe autour de l'échappement. Si un échangeur est percé, Hagerty prévient qu'une odeur de gaz dans l'habitacle est dangereuse."),
          ("La chaleur", "Par temps chaud et au-dessus de 4 000 tr/min, des propriétaires calaient le capot moteur entrouvert avec une courroie, raconte Volkswagen."),
          ("Beaucoup d'entretien", "Vidange tous les 5 000 km, sans filtre à huile, et réglage des soupapes tous les 10 000 km, selon le carnet de 1968. Un peu d'huile autour des tubes de tiges est normal, selon Hagerty.")],
  timeline=[("1934", "Le bureau d'études de Ferdinand Porsche reçoit la commande d'une voiture populaire allemande, avec un moteur refroidi par air."),
            ("1938", "Le premier moteur prévu pour la série : 985 cm³ et 22,5 ch. La première pierre de l'usine est posée le 26 mai."),
            ("1945", "La production en série commence le 27 décembre, sous contrôle britannique, avec un 1 131 cm³ de 25 ch."),
            ("1960", "La 1200 passe à 34 ch, avec le moteur du Combi."),
            ("1972", "Le 17 février, la Coccinelle numéro 15 007 034 dépasse le record de la Ford T, selon Volkswagen."),
            ("1978", "La dernière Coccinelle allemande sort de l'usine d'Emden le 19 janvier."),
            ("1993", "Au Mexique, le moteur reçoit l'injection, des poussoirs hydrauliques et un pot catalytique (1992 selon une autre page de Volkswagen)."),
            ("2003", "La dernière Coccinelle sort de l'usine de Puebla, au Mexique, le 30 juillet : 21 529 464 au total.")],
  sources=[(N1200, "Volkswagen — la Coccinelle 1200"), (E1200, "Volkswagen — les moteurs de la 1200"), (N1100, "Volkswagen — la 1100"), (N1302, "Volkswagen — la 1302"), (N1303, "Volkswagen — la 1303"), (N1600, "Volkswagen — la 1600 mexicaine"), (ENG, "Volkswagen — la technique au fil des ans"), (MIR, "Volkswagen — le vrai miracle"),
           (CH34, "Volkswagen — chronique 1934-1937"), (CH45, "Volkswagen — chronique 1945-1949"), (CH61, "Volkswagen — chronique 1961-1972"), (CH73, "Volkswagen — chronique 1973-1981"), (CH92, "Volkswagen — chronique 1992-2015"), (VWMX, "Volkswagen Mexique — histoire de la Sedán (espagnol)"), (P367, "Porsche — les premières Porsche"),
           (WM55, "Volkswagen — manuel d'atelier 1952-1957" + SC), (WM61, "Volkswagen — manuel d'atelier 1961-1965" + SC), (OM62, "Volkswagen — notice 1962" + SC), (OM68, "Volkswagen — notice 1968" + SC), (BA74, "Volkswagen — notice 1303, 1974 (allemand)" + SC), (BR68, "Volkswagen France — brochure 1968" + SC),
           (HAGUK, "Hagerty — guide d'achat (Royaume-Uni)"), (HAGUS, "Hagerty — guide d'achat (États-Unis)"), (CAR, "CAR — guide d'achat"), (SCCA, "SCCA — Hubert Brundage et la Formule Vee")],
  facts=[("Un carter en magnésium", "Après 1945, le carter du moteur et de la boîte est coulé dans un alliage à environ 90 % de magnésium, plus léger que l'aluminium.", ENG, "Volkswagen — la technique au fil des ans"),
         ("Pas de filtre à huile", "2,5 litres d'huile, nettoyés par une simple grille à sortir et laver à chaque vidange.", OM68, "Volkswagen — notice 1968" + SC),
         ("La turbine est sur la dynamo", "Les deux tournent sur le même axe, entraînés par une courroie depuis le vilebrequin, environ 1,8 fois plus vite que le moteur.", WM61, "Volkswagen — manuel d'atelier 1961-1965" + SC),
         ("500 litres d'air par seconde", "C'est ce que la turbine souffle sur les cylindres à 3 600 tr/min, sur la 1200 de 34 ch.", WM61, "Volkswagen — manuel d'atelier 1961-1965" + SC),
         ("L'huile passe par les tiges", "Les tiges de culbuteurs sont creuses : elles amènent l'huile jusqu'aux culbuteurs, dans les culasses.", WM61, "Volkswagen — manuel d'atelier 1961-1965" + SC),
         ("Le cylindre numéro 3 avait chaud", "Jusqu'en 1970, le radiateur d'huile était placé dans l'air qui refroidissait le cylindre 3. Volkswagen l'a ensuite déplacé.", N1302, "Volkswagen — la 1302"),
         ("La première Porsche roulait en Coccinelle", "La toute première Porsche, la 356 numéro 1 de 1948, utilisait le moteur de 1,1 litre de la Coccinelle, poussé à 35 ch.", P367, "Porsche — les premières Porsche"),
         ("Plus de 1 500 voitures de course", "La Formule Vee, une formule de course avec moteur, boîte et freins de Coccinelle, comptait déjà plus de 1 500 voitures aux États-Unis en 1965.", SCCA, "SCCA — Hubert Brundage et la Formule Vee"),
         ("Autant de défauts qu'un chien a de puces", "C'est ce qu'en disait Heinrich Nordhoff, patron de Volkswagen à partir de 1948, cité par Volkswagen.", MIR, "Volkswagen — le vrai miracle"),
         ("Propre à la fin", "En 1993, la Coccinelle mexicaine respectait la norme européenne Euro 3 grâce à l'injection et à la sonde lambda, selon Volkswagen.", ENG, "Volkswagen — la technique au fil des ans")],
  papers_lead="Trois articles d'ingénieurs, dont deux de Volkswagen, et un livre d'histoire universitaire. Les résumés de deux articles sont gratuits.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Quatre combustions tous les deux tours, une par demi-tour. Sans eau autour des cylindres pour étouffer le bruit, le son est sec et claquant.",
         "admission": "Un seul carburateur, et surtout le souffle de la turbine, qui monte avec le régime.",
         "distribution": "Un seul arbre à cames au centre, et des tiges qui actionnent les 8 soupapes : un cliquetis bien audible.",
         "turbos": "Pas de turbo d'origine. Essayez-en un dans « Modifier le moteur ».",
         "echappement": "Un échappement court, sous le moteur, avec le chauffage autour. C'est le bruit de la Coccinelle qu'on reconnaît de loin."}),
"en": dict(
  engine="beetle", maker="Volkswagen", name="Beetle", num="21", years="Volkswagen · 1938 – 2003", title="Volkswagen Beetle (air-cooled engine)",
  desc="The Volkswagen Beetle's air-cooled flat-four exploded piece by piece: no water, a cooling fan, 21.5 million cars. Its strengths, its faults and its sound.",
  sub="Flat-4 · 1.2 L · air-cooled · central camshaft",
  intro="The Beetle's engine: four cylinders lying flat, at the back of the car, and not a drop of water. A big fan blows air over finned cylinders. It powered 21.5 million Beetles from 1945 to 2003, but also the VW Bus, the first Porsche and thousands of dune buggies.",
  spec_title="34 PS · 1961 Beetle 1200",
  specs=[("Layout", "Flat-4, 8 v., air-cooled"), ("Displacement", "1,192 cc"), ("Bore × stroke", "77 × 64 mm"), ("Compression", "7.0 : 1"), ("Power", "34 PS at 3,600 rpm (US: 41.5 hp SAE)"),
         ("Torque", "82 N·m at 2,000 rpm"), ("Idle", "500 to 550 rpm"), ("Firing order", "1-4-3-2"), ("Official fuel use", "7.5 L/100 km · DIN 70030, steady 86 km/h")],
  lab=[("Cooling", "cyl", [("b4a", "Air"), ("b4e", "Water")]), ("Forced induction", "turbo", [("aucune", "None"), ("simple", "Turbo")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: air-cooled flat-4 · firing order 1-4-3-2 · naturally aspirated · stock exhaust",
  note="3D view · Stock Beetle 1200 engine", idle=(550, "550 rpm", 3600),
  why_title="Why it lasted 65 years",
  why=[("Simplicity", "No water, no radiator", "No coolant to freeze, boil or leak. One camshaft, 2.5 liters of oil, and parts you can change with few tools."),
       ("Toughness", "Flat out all day", "Volkswagen gave the same figure for top speed and cruising speed: 115 km/h. The 1965 manual allowed full speed from the very first day."),
       ("Sharing", "One engine for everything", "The VW Bus, the Karmann Ghia, the first Porsche, dune buggies, Formula Vee racing and even small aircraft used it.")],
  gripes=[("Little power", "34 PS for the 1200, and 46 PS for the last Mexican car, \"a modest 21 PS more than in its early days\", Volkswagen admits. The 1200 took 35 seconds to reach 100 km/h."),
          ("The belt is the cooling", "A single belt drives the fan and the dynamo. \"When this belt breaks, the engine cooling ceases to work\", warns the 1968 manual."),
          ("A heater that smells", "The heater's warm air passes around the exhaust. If a heat exchanger is holed, Hagerty warns that an exhaust smell in the cabin is dangerous."),
          ("Heat", "In hot weather and above 4,000 rpm, some owners propped the engine lid open with a fan belt, Volkswagen recalls."),
          ("A lot of upkeep", "An oil change every 5,000 km, with no oil filter, and valve adjustment every 10,000 km, according to the 1968 schedule. A little oil around the pushrod tubes is normal, says Hagerty.")],
  timeline=[("1934", "Ferdinand Porsche's design office is commissioned to build a German people's car, with an air-cooled engine."),
            ("1938", "The first engine meant for production: 985 cc and 22.5 hp. The factory's foundation stone is laid on May 26."),
            ("1945", "Series production starts on December 27, under British control, with a 1,131 cc, 25 PS engine."),
            ("1960", "The 1200 goes to 34 PS, with the VW Bus engine."),
            ("1972", "On February 17, Beetle number 15,007,034 passes the Ford Model T's record, according to Volkswagen."),
            ("1978", "The last German Beetle leaves the Emden plant on January 19."),
            ("1993", "In Mexico, the engine gets fuel injection, hydraulic lifters and a catalytic converter (1992 according to another Volkswagen page)."),
            ("2003", "The last Beetle leaves the Puebla plant in Mexico on July 30: 21,529,464 in all.")],
  sources=[(N1200, "Volkswagen — the Beetle 1200"), (E1200, "Volkswagen — 1200 engines"), (N1100, "Volkswagen — the 1100"), (N1302, "Volkswagen — the 1302"), (N1303, "Volkswagen — the 1303"), (N1600, "Volkswagen — the Mexican 1600"), (ENG, "Volkswagen — technology through the years"), (MIR, "Volkswagen — the real miracle"),
           (CH34, "Volkswagen — chronicle 1934-1937"), (CH45, "Volkswagen — chronicle 1945-1949"), (CH61, "Volkswagen — chronicle 1961-1972"), (CH73, "Volkswagen — chronicle 1973-1981"), (CH92, "Volkswagen — chronicle 1992-2015"), (VWMX, "Volkswagen Mexico — history of the Sedán (Spanish)"), (P367, "Porsche — the first Porsches"),
           (WM55, "Volkswagen — 1952-1957 workshop manual" + SE), (WM61, "Volkswagen — 1961-1965 workshop manual" + SE), (OM62, "Volkswagen — 1962 owner's manual" + SE), (OM68, "Volkswagen — 1968 owner's manual" + SE), (BA74, "Volkswagen — 1974 1303 manual (German)" + SE), (BR68, "Volkswagen France — 1968 brochure" + SE),
           (HAGUK, "Hagerty — buying guide (UK)"), (HAGUS, "Hagerty — buyer's guide (US)"), (CAR, "CAR — buying guide"), (SCCA, "SCCA — Hubert Brundage and Formula Vee")],
  facts=[("A magnesium crankcase", "After 1945, the engine and gearbox housings were cast in an alloy of about 90% magnesium, lighter than aluminium.", ENG, "Volkswagen — technology through the years"),
         ("No oil filter", "2.5 liters of oil, cleaned by a plain strainer to be taken out and washed at every oil change.", OM68, "Volkswagen — 1968 owner's manual" + SE),
         ("The fan sits on the dynamo", "Both turn on the same shaft, belt-driven from the crankshaft, about 1.8 times faster than the engine.", WM61, "Volkswagen — 1961-1965 workshop manual" + SE),
         ("500 liters of air a second", "That is what the fan blows over the cylinders at 3,600 rpm, on the 34 PS 1200.", WM61, "Volkswagen — 1961-1965 workshop manual" + SE),
         ("Oil travels through the pushrods", "The pushrods are hollow: they carry oil up to the rocker arms, in the heads.", WM61, "Volkswagen — 1961-1965 workshop manual" + SE),
         ("Cylinder number 3 ran warm", "Until 1970, the oil cooler sat in the air that cooled cylinder 3. Volkswagen then moved it.", N1302, "Volkswagen — the 1302"),
         ("The first Porsche ran on a Beetle", "The very first Porsche, the 1948 356 No. 1, used the Beetle's 1.1-liter engine, raised to 35 PS.", P367, "Porsche — the first Porsches"),
         ("More than 1,500 race cars", "Formula Vee, a racing class with a Beetle engine, gearbox and brakes, already had more than 1,500 cars in the US by 1965.", SCCA, "SCCA — Hubert Brundage and Formula Vee"),
         ("As many faults as a dog has fleas", "That is how Heinrich Nordhoff, Volkswagen's boss from 1948, described it, as quoted by Volkswagen.", MIR, "Volkswagen — the real miracle"),
         ("Clean at the end", "In 1993 the Mexican Beetle met the European Euro 3 standard thanks to injection and a lambda probe, according to Volkswagen.", ENG, "Volkswagen — technology through the years")],
  papers_lead="Three engineering papers, two of them by Volkswagen, and an academic history book. Two of the papers have free abstracts.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Four combustions every two turns, one per half turn. With no water around the cylinders to damp it, the sound is dry and clattering.",
         "admission": "A single carburettor, and above all the rush of the fan, which rises with the revs.",
         "distribution": "A single central camshaft, and pushrods working the 8 valves: a clearly audible clatter.",
         "turbos": "No turbo as standard. Try one under \"Modify the engine\".",
         "echappement": "A short exhaust under the engine, with the heater around it. It is the Beetle sound you recognise from afar."}),
}

PARTS = {
"fr": dict(seen={
    "tiges-culbuteurs": "creuses : elles amènent aussi l'huile aux culbuteurs.",
    "carter": "pas de filtre à huile, juste une grille à laver à chaque vidange. 2,5 litres en tout.",
    "distribution": "par pignons, sans courroie ni chaîne : l'arbre à cames est juste sous le vilebrequin.",
    "admission": "un seul carburateur au centre, et deux longues pipes vers les culasses."},
  terms=[("Injection directe ou indirecte", "Carburateur", "L'ancêtre de l'injection : l'air aspiré passe dans un tube étroit et entraîne l'essence avec lui. Simple, mais moins précis qu'une injection électronique."),
    ("Consommation officielle", "Norme DIN 70030", "L'ancienne mesure allemande : la consommation à vitesse constante, aux trois quarts de la vitesse maximale, plus 10 %. Ce n'est pas un parcours mixte comme aujourd'hui."),
    ("Refroidissement par air ou par eau", "Échangeur de chaleur (chauffage)", "Sur la Coccinelle, une enveloppe autour de l'échappement réchauffe l'air envoyé dans l'habitacle. Si l'échappement est percé à cet endroit, des gaz peuvent entrer dans la voiture.")]),
"en": dict(seen={
    "pushrods": "hollow: they also carry oil to the rocker arms.",
    "oil-pan": "no oil filter, just a strainer to wash at every oil change. 2.5 liters in all.",
    "timing": "by gears, with no belt or chain: the camshaft sits just below the crankshaft.",
    "intake": "a single carburettor in the middle, and two long pipes out to the heads."},
  terms=[("Direct or port injection", "Carburettor", "The ancestor of injection: the incoming air goes through a narrow tube and draws the fuel with it. Simple, but less precise than electronic injection."),
    ("Official fuel use", "DIN 70030 standard", "The old German measure: fuel use at a steady speed, three quarters of top speed, plus 10%. It is not a mixed test drive like today's."),
    ("Air or water cooling", "Heat exchanger (heater)", "On the Beetle, a jacket around the exhaust warms the air sent into the cabin. If the exhaust is holed there, fumes can get into the car.")]),
}
