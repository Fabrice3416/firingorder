# Porsche "Mezger" flat-six. Facts checked 11-13 Dec 2026 (Porsche documents first, no Wikipedia).
TEMPLATE, SLUG = "ej20", "mezger"
FORBIDDEN = ["Subaru", "EJ20", "Impreza", "WRX", "Legacy", "1-3-2-4", "ej20"]

BRO = "https://xr793.com/wp-content/uploads/2020/07/2009-Porsche-911-GT3.pdf"
PCL = "https://porsche.com/pap/accessoriesandservice/classic/models/997/997-gt3"
EVO = "https://www.evo.co.uk/porsche/911-gt3/6503/porsche-911-gt3-997-2006-2011-the-ultimate-modern-classic"
EVO40 = "https://www.evo.co.uk/porsche/911-gt3/204732/9972-porsche-911-gt3-rs-40-review-history-and-specs-of-an-icon"
PK = "https://www.pistonheads.com/news/general-pistonheads/991-gt3-full-press-pack/27250"
H996T = "https://www.hagerty.com/media/car-profiles/porsche-996-turbo-the-budget-959/"
H996 = "https://www.hagerty.com/media/market-trends/your-handy-porsche-996-buyers-guide/"
FLAT = "https://newsroom.porsche.com/en/innovation/engineering/porsche-flat-engine-sports-car-tradition-design-principle-internal-combustion-engine-lightweight-power-dynamic-15767.html"
OBIT = "https://newsroom.porsche.com/en/2020/company/porsche-mourns-death-of-hans-mezger-21199.html"
RS4 = "https://prnewswire.com/news-releases/porsche-911-gt3-rs-40-biggest-911-engine-ever-offered-120846624.html"
HIST = "https://newsroom.porsche.com/en/press-kits/911-GT3/History--911-GT3.html"
P25 = "https://newsroom.porsche.com/en/2024/history/porsche-911-gt3-25-years-performance-37556.html"
P20 = "https://newsroom.porsche.com/en/2019/products/porsche-20-years-911-gt3-jubilee-six-generations-18311.html"
ACO = "https://www.24h-lemans.com/en/news/the-20th-anniversary-of-the-1998-24-hours-of-le-mans-49541"
TG40 = "https://www.topgear.com/car-news/porsche-911-gt3-rs-40-driven"
MSM = "https://www.motorsportmagazine.com/articles/road-cars/the-mezger-engine-porsche-legend-created-by-a-genius"
T911 = "https://web.archive.org/web/20200101184433/https://www.total911.com/technology-explained-mezger-engine/"
EPA = "https://web.archive.org/web/20250823052748/https://www.fueleconomy.gov/feg/bymodel/2010_Porsche_911.shtml"
P = {"turbo2001": "https://doi.org/10.4271/2001-01-0245", "mtz2000": "https://doi.org/10.1007/bf03227310", "atz2007": "https://doi.org/10.1007/bf03246999",
     "mtz50": "https://doi.org/10.1007/s38313-014-0005-3", "mtz2012": "https://doi.org/10.1007/s38313-012-0196-4"}
TITLES = {"turbo2001": "VarioCam Plus - A Highlight of the Porsche 911 Turbo Engine", "mtz2000": "Der neue Motor des Porsche 911 Turbo",
          "atz2007": "The mechanics of the Porsche 6-cylinder bi-turbo engine with VTG", "mtz50": "50 Years of Porsche Flat-Six Engines",
          "mtz2012": "The Flat Engines in the New Porsche 911 Carrera"}
META = {"turbo2001": "C. Brüstle, D. Schwarzenthal (Porsche) · SAE 2001-01-0245, 2001", "mtz2000": "M. Beer, W. Held, M. Kerkau, A. Rehr · MTZ 61(11), 2000",
        "atz2007": "H.-J. Neusser · ATZautotechnology 7(3), 2007", "mtz50": "J. Kerner, T. Wasserbäch, M. Baumann, F. Maier · MTZ worldwide 75(1), 2014",
        "mtz2012": "J. Kerner, T. Wasserbäch, M. Kerkau, M. Baumann · MTZ worldwide 73(7-8), 2012"}
papers = lambda what: [(P[k], TITLES[k], META[k], what[k]) for k in P]

C = {
"fr": dict(
  engine="mezger", maker="Porsche", name="Mezger", num="10", years="Porsche · 1999 – 2012", title="Porsche Mezger (911 GT3)",
  desc="Le 6 cylindres à plat Porsche des 911 GT3, dit « Mezger », éclaté pièce par pièce : issu du Mans, bielles en titane, carter sec et 8 500 tr/min.",
  sub="6 à plat (boxer) · 3,8 L · atmosphérique · carter sec",
  intro="Le moteur des premières 911 GT3, surnommé du nom de l'ingénieur Hans Mezger. Porsche le décrit comme une évolution du moteur de la 911 GT1, victorieuse au Mans en 1998. Six cylindres couchés à plat, des bielles en titane, et 435 ch sans turbo à 7 600 tr/min dans sa version 3,8 litres.",
  spec_title="911 GT3 3.8 (2009)",
  specs=[("Architecture", "6 à plat (boxer), 24 s."), ("Cylindrée", "3 797 cm³"), ("Alésage × course", "102,7 × 76,4 mm"), ("Compression", "12,0 : 1"),
         ("Puissance", "435 ch à 7 600 tr/min"), ("Couple", "430 N·m à 6 250 tr/min"), ("Régime maxi", "8 500 tr/min"), ("Consommation officielle", "12,8 L/100 km · 911 GT3 2009, cycle européen")],
  lab=[("Nombre de cylindres", "cyl", [("b6", "6"), ("b4e", "4")]), ("Suralimentation", "turbo", [("aucune", "Aucune"), ("bi", "Biturbo")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 6 à plat (boxer) · ordre d'allumage une explosion tous les tiers de tour · atmosphérique · échappement d'origine",
  note="Vue isométrique · Porsche Mezger 3.8 d'origine (911 GT3)", idle=(850, "850 tr/min", 8000),
  why_title="Pourquoi c'est une légende",
  why=[("La course", "Né au Mans", "Porsche présente le moteur de la première GT3, en 1999, comme une évolution de celui de la 911 GT1, qui venait de signer un doublé aux 24 Heures du Mans 1998."),
       ("Le régime", "8 500 tr/min", "Des bielles en titane très légères et des pistons forgés réduisent la masse à lancer et à arrêter à chaque tour. Le 3,8 litres tourne jusqu'à 8 500 tr/min et sort 115 ch par litre, sans turbo."),
       ("L'équilibre", "Six cylindres à plat", "Couchés, les cylindres abaissent le centre de gravité de la voiture. Et selon Porsche, le 6 à plat est particulièrement doux : les forces de ses pièces en mouvement s'annulent entre elles.")],
  gripes=[("Un entretien coûteux", "Sur les GT3 et Turbo de la génération 996, beaucoup d'interventions obligent à déposer le moteur pour atteindre la pièce, note Hagerty : la facture monte vite."),
          ("Des conduites d'eau collées", "Sur les 996 GT3 et Turbo et sur la 997 Turbo, des raccords du circuit de refroidissement étaient collés en usine. En usage intensif, la colle peut lâcher et vider le liquide ; on les soude ou on les goupille."),
          ("Rugueux à bas régime", "Les essayeurs des versions RS le décrivent comme bruyant et saccadé au ralenti, avec un volant moteur qui claque. Il faut monter dans les tours pour qu'il chante."),
          ("Plus complexe à fabriquer", "Un moteur à plat demande plus de pièces et de travail qu'un moteur en ligne, reconnaît Porsche."),
          ("Arrivé au bout", "En 2013, Porsche le remplace : son potentiel était, selon la marque, largement épuisé. Le nouveau moteur de la GT3 pèse environ 25 kg de moins.")],
  timeline=[("1963", "Selon Porsche, Hans Mezger conçoit le 6 cylindres à plat refroidi par air de la future 911."),
            ("1998", "La 911 GT1 signe un doublé aux 24 Heures du Mans, avec un 6 cylindres biturbo de 3,2 litres."),
            ("1999", "La première 911 GT3 est présentée à Genève en mars : 3,6 litres et 360 ch, soit 100 ch par litre."),
            ("2006", "Sur la 997, la GT3 passe à 415 ch."),
            ("2009", "Le moteur grandit à 3,8 litres et atteint 435 ch."),
            ("2011", "La GT3 RS 4.0 et ses 500 ch, produite à 600 exemplaires : la dernière voiture de route à recevoir ce moteur."),
            ("2013", "La nouvelle GT3 est la première dont le moteur ne dérive plus du Mezger."),
            ("2020", "Hans Mezger meurt le 10 juin, à 90 ans.")],
  sources=[(BRO, "Porsche — brochure 911 GT3 2009 (copie)"), (PCL, "Porsche Classic — 997 GT3"), (HIST, "Porsche — histoire de la 911 GT3"), (P25, "Porsche — 25 ans de GT3"),
           (FLAT, "Porsche — la tradition du moteur à plat"), (OBIT, "Porsche — disparition de Hans Mezger"), (RS4, "Porsche — la GT3 RS 4.0 (2011)"),
           (PK, "PistonHeads — dossier de presse Porsche 991 GT3"), (ACO, "24 Heures du Mans — l'édition 1998"), (EVO, "Evo — la 997 GT3"), (EVO40, "Evo — la GT3 RS 4.0"),
           (TG40, "Top Gear — la GT3 RS 4.0"), (H996, "Hagerty — guide d'achat 996"), (EPA, "EPA — 911 GT3 2010 (copie archivée)")],
  facts=[("La panne qu'il n'a pas", "Les 911 Carrera de la même époque sont connues pour la casse d'un roulement d'arbre intermédiaire, dit « IMS ». Le Mezger a bien un arbre intermédiaire, mais il n'est pas touché par cette panne.", T911, "Total 911 — le moteur Mezger (copie archivée)"),
         ("L'huile aspirée jusque dans les culasses", "Deux pompes dans chaque culasse et deux autres dans le carter renvoient l'huile vers un réservoir séparé, pour garder une pression d'huile constante quelles que soient les sollicitations.", BRO, "Porsche — brochure 911 GT3 2009 (copie)"),
         ("Un carter en dépression", "Les pompes à huile créent une pression plus basse que l'air ambiant dans le carter : les pistons rencontrent moins de résistance, et le moteur gagne en puissance.", BRO, "Porsche — brochure 911 GT3 2009 (copie)"),
         ("Une admission à résonance", "Deux volets s'ouvrent l'un après l'autre dans l'admission : fermés à bas régime, un seul ouvert à mi-régime, les deux à haut régime.", BRO, "Porsche — brochure 911 GT3 2009 (copie)"),
         ("Le calage variable des deux côtés", "Sur le 3,8 litres, le système VarioCam de Porsche décale aussi les arbres à cames d'échappement, et plus seulement ceux d'admission.", BRO, "Porsche — brochure 911 GT3 2009 (copie)"),
         ("Des cylindres revêtus", "Les parois des cylindres sont couvertes de Nikasil, un revêtement de nickel et de carbure de silicium très résistant à l'usure.", BRO, "Porsche — brochure 911 GT3 2009 (copie)"),
         ("Aussi en version turbo", "La même famille a équipé les 911 Turbo et GT2 des générations 996 et 997. Mais pas la 911 Turbo de 2010, passée à la nouvelle famille de moteurs.", MSM, "Motor Sport — le moteur Mezger"),
         ("Pourquoi 4,0 litres", "Pour la RS 4.0, Porsche a allongé la course : il n'y avait plus la place d'élargir les cylindres, explique Top Gear. Le vilebrequin vient tel quel de la 911 GT3 RSR de course.", RS4, "Porsche — la GT3 RS 4.0 (2011)"),
         ("Faite pour rouler sur circuit", "Selon Porsche, environ 80 % des 911 GT3 produites roulent régulièrement sur circuit.", P20, "Porsche — six générations de GT3")],
  papers_lead="Aucun article trouvé ne porte sur le moteur de la GT3 lui-même : voici les plus proches, sur les 6 cylindres à plat Porsche. Titres en langue originale ; la plupart sont payants.",
  papers=papers({"turbo2001": "La distribution variable du moteur de la 911 Turbo : calage et levée des soupapes.", "mtz2000": "Le moteur de la 911 Turbo de 2000, de la même famille que celui de la GT3 (en allemand).",
                 "atz2007": "Le 6 cylindres biturbo de la 911 Turbo, avec ses turbos à géométrie variable.", "mtz50": "Un demi-siècle de 6 cylindres à plat chez Porsche.",
                 "mtz2012": "Le moteur de la 911 Carrera de 2012, dont la famille a servi de base à la GT3 suivante."}),
  sound={"explosions": "Six combustions tous les deux tours, à intervalles réguliers, réparties entre les deux rangées : grave en bas, puis un hurlement quand le régime monte.",
         "admission": "L'admission à deux volets de résonance : elle change de voix quand ils s'ouvrent.",
         "distribution": "Quatre arbres à cames entraînés par chaîne et 24 soupapes : un cliquetis serré.",
         "turbos": "Aucun sur la GT3. Le biturbo de « Modifier le moteur » évoque les 911 Turbo et GT2 de la même famille.",
         "echappement": "Un collecteur de chaque côté, un pour chaque rangée de trois cylindres."}),
"en": dict(
  engine="mezger", maker="Porsche", name="Mezger", num="10", years="Porsche · 1999 – 2012", title="Porsche Mezger (911 GT3)",
  desc="Porsche's 911 GT3 flat-six, known as the \"Mezger\", exploded piece by piece: Le Mans roots, titanium rods, dry sump and 8,500 rpm.",
  sub="Flat-6 (boxer) · 3.8 L · naturally aspirated · dry sump",
  intro="The engine of the first 911 GT3s, nicknamed after engineer Hans Mezger. Porsche describes it as a development of the engine from the 911 GT1, which won Le Mans in 1998. Six cylinders lying flat, titanium rods, and 435 PS at 7,600 rpm with no turbo in 3.8-liter form.",
  spec_title="911 GT3 3.8 (2009)",
  specs=[("Layout", "Flat-6 (boxer), 24 v."), ("Displacement", "3,797 cc"), ("Bore × stroke", "102.7 × 76.4 mm"), ("Compression", "12.0 : 1"),
         ("Power", "435 PS at 7,600 rpm"), ("Torque", "430 N·m at 6,250 rpm"), ("Max revs", "8,500 rpm"), ("Official fuel use", "12.8 L/100 km · 2009 911 GT3, European cycle")],
  lab=[("Number of cylinders", "cyl", [("b6", "6"), ("b4e", "4")]), ("Forced induction", "turbo", [("aucune", "None"), ("bi", "Twin-turbo")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: flat-6 boxer · firing order one combustion every third of a turn · naturally aspirated · stock exhaust",
  note="Isometric view · Stock Porsche Mezger 3.8 (911 GT3)", idle=(850, "850 rpm", 8000),
  why_title="Why it's a legend",
  why=[("Racing", "Born at Le Mans", "Porsche presents the first GT3 engine, in 1999, as a development of the one in the 911 GT1, which had just finished first and second at the 1998 Le Mans 24 Hours."),
       ("The revs", "8,500 rpm", "Very light titanium rods and forged pistons cut the mass that has to be thrown and stopped every turn. The 3.8 revs to 8,500 rpm and makes 115 PS per liter with no turbo."),
       ("Balance", "Six cylinders lying flat", "Lying down, the cylinders lower the car's center of gravity. And according to Porsche the flat-six is especially smooth: the forces of its moving parts cancel each other out.")],
  gripes=[("Costly upkeep", "On 996-generation GT3s and Turbos, many jobs require taking the engine out to reach the part, Hagerty notes: the bill climbs fast."),
          ("Bonded coolant pipes", "On the 996 GT3 and Turbo and the 997 Turbo, cooling-system fittings were glued at the factory. Under hard use the bond can fail and dump the coolant; the fix is to weld or pin them."),
          ("Rough at low revs", "Testers of the RS versions describe it as noisy and lumpy at idle, with a chattering flywheel. It needs revs before it sings."),
          ("Harder to build", "A flat engine takes more parts and more work than an inline one, Porsche admits."),
          ("At the end of its road", "Porsche replaced it in 2013: its potential was, in the company's words, largely exhausted. The GT3's new engine weighs about 25 kg less.")],
  timeline=[("1963", "According to Porsche, Hans Mezger designs the air-cooled flat-six of the future 911."),
            ("1998", "The 911 GT1 finishes first and second at the Le Mans 24 Hours, with a 3.2-liter twin-turbo flat-six."),
            ("1999", "The first 911 GT3 is shown in Geneva in March: 3.6 liters and 360 PS, or 100 PS per liter."),
            ("2006", "In the 997, the GT3 reaches 415 PS."),
            ("2009", "The engine grows to 3.8 liters and 435 PS."),
            ("2011", "The 500 PS GT3 RS 4.0, 600 cars built: the last road car to get this engine."),
            ("2013", "The new GT3 is the first whose engine is no longer based on the Mezger."),
            ("2020", "Hans Mezger dies on June 10, aged 90.")],
  sources=[(BRO, "Porsche — 2009 911 GT3 brochure (copy)"), (PCL, "Porsche Classic — 997 GT3"), (HIST, "Porsche — 911 GT3 history"), (P25, "Porsche — 25 years of the GT3"),
           (FLAT, "Porsche — the flat engine tradition"), (OBIT, "Porsche — Hans Mezger's death"), (RS4, "Porsche — the GT3 RS 4.0 (2011)"),
           (PK, "PistonHeads — Porsche 991 GT3 press pack"), (ACO, "Le Mans 24 Hours — the 1998 race"), (EVO, "Evo — the 997 GT3"), (EVO40, "Evo — the GT3 RS 4.0"),
           (TG40, "Top Gear — the GT3 RS 4.0"), (H996, "Hagerty — 996 buyer's guide"), (EPA, "EPA — 2010 911 GT3 (archived copy)")],
  facts=[("The failure it doesn't have", "911 Carreras of the same era are known for a failing intermediate-shaft bearing, the \"IMS\". The Mezger does have an intermediate shaft, but it isn't affected by that failure.", T911, "Total 911 — the Mezger engine (archived copy)"),
         ("Oil drawn right out of the heads", "Two pumps in each cylinder head and two more in the crankcase send the oil back to a separate tank, to keep oil pressure steady whatever the load.", BRO, "Porsche — 2009 911 GT3 brochure (copy)"),
         ("A crankcase under vacuum", "The oil pumps keep the pressure in the crankcase below that of the outside air: the pistons meet less resistance, and the engine gains power.", BRO, "Porsche — 2009 911 GT3 brochure (copy)"),
         ("A resonance intake", "Two flaps open one after the other in the intake: both closed at low revs, one open in the mid-range, both open at high revs.", BRO, "Porsche — 2009 911 GT3 brochure (copy)"),
         ("Variable timing on both sides", "On the 3.8, Porsche's VarioCam system also shifts the exhaust camshafts, no longer just the intake ones.", BRO, "Porsche — 2009 911 GT3 brochure (copy)"),
         ("Coated cylinders", "The cylinder walls are covered in Nikasil, a very hard-wearing coating of nickel and silicon carbide.", BRO, "Porsche — 2009 911 GT3 brochure (copy)"),
         ("Turbocharged too", "The same family powered the 911 Turbo and GT2 of the 996 and 997 generations. But not the 2010 911 Turbo, which moved to the new engine family.", MSM, "Motor Sport — the Mezger engine"),
         ("Why 4.0 liters", "For the RS 4.0, Porsche lengthened the stroke: there was no room left to widen the cylinders, Top Gear explains. The crankshaft comes straight from the 911 GT3 RSR race car.", RS4, "Porsche — the GT3 RS 4.0 (2011)"),
         ("Made for the track", "According to Porsche, about 80% of all 911 GT3s built are regularly driven on race tracks.", P20, "Porsche — six GT3 generations")],
  papers_lead="No paper was found about the GT3 engine itself: these are the closest, on Porsche's flat-sixes. Most are paywalled.",
  papers=papers({"turbo2001": "The 911 Turbo engine's variable valvetrain: both timing and lift.", "mtz2000": "The 2000 911 Turbo engine, from the same family as the GT3's (in German).",
                 "atz2007": "The 911 Turbo's twin-turbo flat-six, with variable-geometry turbos.", "mtz50": "Half a century of flat-sixes at Porsche.",
                 "mtz2012": "The 2012 911 Carrera engine, whose family became the base of the next GT3's."}),
  sound={"explosions": "Six combustions every two turns, evenly spaced and shared between the two banks: gruff low down, then a howl as the revs climb.",
         "admission": "The intake with two resonance flaps: its voice changes as they open.",
         "distribution": "Four chain-driven camshafts and 24 valves: a tight ticking.",
         "turbos": "None on the GT3. The twin-turbo in \"Modify the engine\" hints at the 911 Turbo and GT2 of the same family.",
         "echappement": "One manifold on each side, one for each bank of three cylinders."}),
}
