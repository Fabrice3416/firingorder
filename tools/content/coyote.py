# Ford 5.0 Coyote V8 (Mustang GT). Facts checked 15 Dec 2026 (Ford Performance technical reference and crate-engine sheets, Ford releases, Re-checked 16 Dec 2026: Lyman class certification pending.
# Ford Europe spec sheets, NHTSA bulletins and recalls, EPA data; no Wikipedia).
# Firing order 1-5-4-8-6-3-7-2: four Ford documents (Gen 1-3). Ford numbering (1-4 right bank) only from specialists: the 3D maps it to the model.
# Not shown because unsourced: Gen 1-2 bore liners, Gen 4 firing order, "Road Runner"/"Voodoo" as Ford names, Mustang oil-burning TSB (F-150 only).
# Traps: Gen 3 peak rpm 6,500 (Ford Performance) vs 7,000 (Ford Europe): the page uses Ford Europe. Predator (GT500) is cross-plane.
TEMPLATE, SLUG = "ls3", "coyote"
FORBIDDEN = ["LS3", "Corvette", "Chevrolet", "ls3.html", "culbut", "pushrod", "Pushrod"]
W = "https://web.archive.org/web/"
FP = "https://performanceparts.ford.com/download/"
CTR = "https://www.performanceparts.ford.com/download/PDFS/Coyote%20Technical%20Reference2.pdf"
A50SC = FP + "instructionsheets/FordInstShtM-6007-A50SC.pdf"
A50NAB = FP + "instructionsheets/IS_M-6007-A50NAB_100121.PDF"
A52XS = FP + "instructionsheets/FORDINSTSHTM-6007-A52XS.PDF"
G4 = "https://www.ford.com/product/50l-gen-4-mustang-crate-engine-w-flywheel-p2959841009"
SD = "https://ophelia.sdsu.edu:8443/ford/03-03-2012/news-center/press-releases-detail/"
F09 = SD + "pr-the-50liter-is-back2658-2011-ford-31645.html"
F150 = SD + "pr-all-new-ford-f150-powertrain-33096.html"
BOSS = SD + "pr-the-boss-is-back2658-2012-ford-33064.html"
GT350 = W + "20141129023130/https://media.ford.com/content/fordmedia/fna/us/en/news/2014/11/17/shelby-gt350-mustang-the-legend-returns.html"
F17 = W + "20170803094448/https://media.ford.com/content/fordmedia/fna/us/en/news/2017/07/24/fastest-mustang-GT.html"
GT500 = W + "20190210032720/https://media.ford.com/content/fordmedia/fna/us/en/news/2019/01/14/most-powerful-street-legal-ford-in-history-all-new-shelby-gt500.html"
F22 = W + "20230111113404/https://performance.ford.com/enthusiasts/media-room/2022/12/mustang-ho-ho-ho-horsepower.html"
FEU18 = W + "20210924023117/https://media.ford.com/content/dam/fordmedia/Europe/documents/productReleases/Mustang/2018Ford_Mustang_Tech_Spec_EU.pdf"
FEU22 = W + "20240316090146/https://media.ford.com/content/dam/fordmedia/Europe/documents/en/2022/2022_Mustang_Tech_Spec_EU.pdf"
FEU15 = W + "20230204000606/https://media.ford.com/content/fordmedia/feu/en/news/2015/04/27/all-new-mustang-sprints-0-100-km-h-in-under-5-seconds--2-200-ord.html"
ADAC = "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mustang/1generation-facelift/290156"
TICK = "https://static.nhtsa.gov/odi/tsbs/2024/MC-10251951-0001.pdf"
OIL = "https://static.nhtsa.gov/odi/tsbs/2019/MC-10169811-0001.pdf"
R455 = "https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25V455-6934.pdf"
W16 = "https://www.wardsauto.com/news/archive-wards-ford-s-5-2l-high-revving-masterpiece/788514/"
CD = "https://www.caranddriver.com/ford/mustang-2024"
HAL = "https://support.haltech.com/portal/en/kb/articles/coyote-engine"
LYMAN = "https://www.courtlistener.com/docket/29086693/lyman-v-ford-motor-company/"
PAPERS = [("https://doi.org/10.4271/2019-01-5003", "Variable Cam Timing (VCT) Knock Root Cause Analysis and Failure Mode Prevention", "M. Moetakef, D. Paul, G. Festag (Ford) · SAE 2019-01-5003, 2019",
           "Un bruit de calage variable sur un V8 Ford, et sa cause. L'article ne nomme pas le moteur. Payant.", "A variable cam timing noise on a Ford V8, and its cause. The paper does not name the engine. Paywalled."),
          ("https://doi.org/10.1115/ICES2006-1391", "Thermal Spraying of Aluminium Cylinder Bores by the Ford PTWA Spray Process", "C. Verpoort, W. Blume, R. Ehrenpreis et al. (Ford) · ASME ICES 2006",
           "Le métal projeté dans les cylindres, la technique du Coyote depuis 2018. Payant.", "Metal sprayed inside the cylinders, the Coyote's technique since 2018. Paywalled."),
          ("https://doi.org/10.31399/asm.cp.itsc2011p0473", "Friction Improvement of New Generations of Engines by PTWA Cylinder Bore Coating and New Piston Rings", "L. Schramm, C. Verpoort et al. · ITSC 2011",
           "Combien de frottement ce revêtement fait gagner. Résumé gratuit.", "How much friction the coating saves. Free abstract."),
          ("https://doi.org/10.4271/942474", "A Feasibility Study of the Ford 4.6L 4-Valve Modular V8 Engine for Use in Road Racing Applications", "D. Yerace, D. Corn · SAE 942474, 1994",
           "L'ancêtre à 4 soupapes par cylindre, préparé pour la course. Payant.", "The four-valve ancestor, prepared for racing. Paywalled.")]
AC, AA = " (copie archivée)", " (archived copy)"
ORDER = "1-5-4-8-6-3-7-2"

C = {
"fr": dict(
  engine="coyote", maker="Ford", name="Coyote 5.0", num="20", years="Ford · 2011 – aujourd'hui", title="Ford Coyote 5.0 (Mustang GT)",
  desc="Le V8 Coyote 5.0 de la Ford Mustang GT éclaté pièce par pièce : quatre arbres à cames, deux injections, de 412 à 500 ch. Ses forces, ses défauts et son son.",
  sub="V8 · 5,0 L · atmosphérique · double arbre à cames",
  intro="Le V8 de la Mustang GT depuis 2011, et celui des pick-up F-150. Un V8 américain classique par son vilebrequin croisé et son grondement, mais moderne par sa tête : quatre arbres à cames et 32 soupapes, là où beaucoup de V8 américains n'en ont qu'un seul au centre du bloc.",
  spec_title="450 ch · Mustang GT 2018 (Europe)",
  specs=[("Architecture", "V8, 32 s., vilebrequin croisé"), ("Cylindrée", "5 038 cm³"), ("Alésage × course", "93,0 × 92,7 mm"), ("Compression", "12,0 : 1"), ("Puissance", "450 ch à 7 000 tr/min"),
         ("Couple", "529 N·m à 4 600 tr/min"), ("Régime maxi", "7 500 tr/min"), ("Ordre d'allumage", ORDER), ("Consommation officielle", "11,2 à 12,1 L/100 km · cycle WLTP")],
  lab=[("Vilebrequin", "cyl", [("8", "Croisé"), ("v8f", "Plat (GT350)")]), ("Suralimentation", "turbo", [("aucune", "Aucune"), ("compresseur", "Compresseur (GT500)")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read=f"Configuration : V8 cross-plane · ordre d'allumage {ORDER} · atmosphérique · échappement d'origine",
  note="Vue isométrique · Ford Coyote 5.0 d'origine (Mustang GT)", idle=(650, "650 tr/min", 7000),
  why_title="Pourquoi on l'aime",
  why=[("Le son", "Le grondement du V8", "Avec un vilebrequin croisé, chaque rangée de cylindres reçoit ses explosions à intervalles irréguliers. C'est ce qui donne le roulement grave typique du V8 américain."),
       ("Les tours", "Jusqu'à 7 500 tr/min", "Ses quatre arbres à cames et ses 32 soupapes lui permettent de monter haut. La zone rouge est passée de 6 500 tr/min sur l'ancien 5.0 à 7 000, puis 7 500 depuis 2018."),
       ("La progression", "De 412 à 500 ch", "Sans turbo et avec à peu près la même cylindrée : 412 ch en 2011, 460 en 2018, 500 pour la Mustang Dark Horse de 2024 (chiffres américains).")],
  gripes=[("Le tic-tac après la vidange", "Un bruit de machine à écrire au ralenti, moteur chaud. Ford dit aux garages que c'est « une caractéristique de fonctionnement » du 5.0, sans danger, et qu'il ne faut rien réparer. Ford n'en donne pas la cause."),
          ("L'huile sur les F-150", "Sur les pick-up F-150 de 2018 à 2020, Ford a reconnu une consommation d'huile anormale et changé le logiciel et la jauge. Une action en justice est toujours en cours au Michigan : en décembre 2026, le juge devait encore décider si elle peut être jugée comme action de groupe. Aucun bulletin de ce type n'a été trouvé pour la Mustang."),
          ("Gourmand", "Entre 11,2 et 12,1 L/100 km en Europe sur la Mustang de 2018. Car and Driver a vu environ 13 L/100 km avec la Dark Horse, la plus gourmande de la gamme selon le magazine."),
          ("Quelques rappels", "Le plus important : en 2025, une pompe à essence pouvant lâcher et caler le moteur, sur des Mustang 5.0 de 2021 et 2022."),
          ("La boîte manuelle, pas le moteur", "Les plaintes sur la boîte manuelle des premières Mustang ont fait l'objet d'une enquête américaine, close sans rappel. Le moteur n'était pas en cause.")],
  timeline=[("2009", "Le 28 décembre, Ford annonce le nouveau 5.0 de la Mustang GT 2011 : 412 ch et une zone rouge à 7 000 tr/min."),
            ("2010", "Le 5.0 arrive dans le pick-up F-150, réglé pour tracter. La Mustang Boss 302 est dévoilée en août."),
            ("2015", "Nouvelle Mustang, vendue pour la première fois en Europe : 421 ch. Le cousin à vilebrequin plat de la Shelby GT350 sort la même année."),
            ("2018", "Troisième génération : cylindrée portée à 5 038 cm³, deux injecteurs par cylindre, 7 500 tr/min."),
            ("2019", "La Shelby GT500 reçoit un cousin de 5,2 litres avec compresseur : 760 ch."),
            ("2022", "Le 15 décembre, Ford annonce la quatrième génération, avec deux papillons d'admission : 480 ch, et 500 ch pour la Dark Horse.")],
  sources=[(CTR, "Ford Performance — référence technique 2011-2019"), (A50SC, "Ford Racing — fiche du moteur 2011"), (A50NAB, "Ford Performance — fiche du moteur 2018"), (G4, "Ford — moteur de 4e génération"), (F09, "Ford — annonce du 5.0, 2009 (copie)"), (F150, "Ford — le F-150, 2010 (copie)"), (BOSS, "Ford — la Boss 302 (copie)"),
           (GT350, "Ford — la Shelby GT350" + AC), (F17, "Ford — la Mustang GT 2018" + AC), (GT500, "Ford — la Shelby GT500" + AC), (F22, "Ford — la Mustang 2024" + AC), (FEU15, "Ford Europe — arrivée en Europe" + AC), (FEU18, "Ford Europe — fiche 2018" + AC), (FEU22, "Ford Europe — fiche 2022" + AC), (ADAC, "ADAC — fiche Mustang GT (allemand)"),
           (TICK, "Ford — note sur le tic-tac, 2024 (NHTSA)"), (OIL, "Ford — bulletin huile F-150 (NHTSA)"), (LYMAN, "CourtListener — le procès Lyman contre Ford"), (R455, "NHTSA — rappel 25V-455"), (W16, "WardsAuto — le 5.2 de la GT350"), (CD, "Car and Driver — Mustang 2024"), (HAL, "Haltech — le Coyote")],
  facts=[("Un nom venu d'un hall d'entrée", "Pendant le développement, les ingénieurs passaient chaque jour devant un V8 de course Coyote d'Indianapolis exposé dans le hall. Ford n'en dit pas plus sur le nom.", F09, "Ford — annonce du 5.0, 2009 (copie)"),
         ("Deux injecteurs par cylindre", "Depuis 2018, chaque cylindre a un injecteur dans le conduit d'admission et un autre directement dans la chambre. Le taux de compression passe de 11 à 12.", F17, "Ford — la Mustang GT 2018" + AC),
         ("Des cylindres sans chemise", "Depuis 2018, l'intérieur des cylindres est recouvert d'une couche de métal projeté, une technique reprise de la Shelby GT350.", CTR, "Ford Performance — référence technique"),
         ("Deux papillons depuis 2024", "La quatrième génération respire par deux papillons de 80 mm, une première dans sa catégorie selon Ford.", F22, "Ford — la Mustang 2024" + AC),
         ("Des pots qui ne servent qu'au son", "La Boss 302 avait deux sorties d'échappement sur les côtés. Selon Ford, elles laissaient passer très peu de gaz, mais beaucoup de son.", BOSS, "Ford — la Boss 302 (copie)"),
         ("6 ch grâce à l'échappement", "En 2024, la Mustang GT passe de 480 à 486 ch avec l'échappement à clapets en option.", F22, "Ford — la Mustang 2024" + AC),
         ("Réglé pour tracter", "Dans le F-150 de 2011, le même moteur avait un taux de compression plus bas, 10,5 au lieu de 11, pour éviter le cliquetis en tractant.", F150, "Ford — le F-150, 2010 (copie)"),
         ("Construit au Canada", "Selon Ford, le 5.0 est fabriqué à l'usine d'Essex, à Windsor, en Ontario. C'est écrit dans l'annonce du F-150 en 2010.", F150, "Ford — le F-150, 2010 (copie)"),
         ("Le cousin signé à la main", "Le 5,2 litres à vilebrequin plat de la GT350 était monté par deux personnes, qui le signaient. Presque aucune pièce n'est commune avec les autres V8 Ford.", W16, "WardsAuto — le 5.2 de la GT350"),
         ("Un compresseur à l'envers", "Sur la GT500, le compresseur est monté tête en bas dans le V du moteur, pour garder le poids le plus bas possible. Essayez-le plus haut.", GT500, "Ford — la Shelby GT500" + AC)],
  papers_lead="Aucun article scientifique de Ford ne porte sur le Coyote lui-même. Voici les plus proches : ses techniques et son ancêtre de course.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Huit combustions tous les deux tours, une par quart de tour. Avec le vilebrequin croisé, chaque rangée les reçoit irrégulièrement : le roulement grave du V8.",
         "admission": "Un grand collecteur en plastique au milieu du V. Depuis 2024, deux papillons au lieu d'un.",
         "distribution": "Quatre arbres à cames entraînés par chaînes, 32 soupapes et un calage variable sur chaque arbre.",
         "turbos": "Pas de turbo. Essayez le compresseur de la Shelby GT500 dans « Modifier le moteur ».",
         "echappement": "Un collecteur à l'extérieur de chaque rangée. Essayez aussi le vilebrequin plat de la GT350 : le son devient aigu et régulier."}),
"en": dict(
  engine="coyote", maker="Ford", name="Coyote 5.0", num="20", years="Ford · 2011 – today", title="Ford Coyote 5.0 (Mustang GT)",
  desc="The Ford Mustang GT's 5.0 Coyote V8 exploded piece by piece: four camshafts, two injection systems, from 412 to 500 hp. Its strengths, its faults and its sound.",
  sub="V8 · 5.0 L · naturally aspirated · twin cam",
  intro="The Mustang GT's V8 since 2011, and the F-150 pickup's. A classic American V8 in its cross-plane crank and its rumble, but modern in its heads: four camshafts and 32 valves, where many American V8s have a single camshaft in the middle of the block.",
  spec_title="450 PS · 2018 Mustang GT (Europe)",
  specs=[("Layout", "V8, 32 v., cross-plane crank"), ("Displacement", "5,038 cc"), ("Bore × stroke", "93.0 × 92.7 mm"), ("Compression", "12.0 : 1"), ("Power", "450 PS at 7,000 rpm (US: 460 hp)"),
         ("Torque", "529 N·m at 4,600 rpm"), ("Max revs", "7,500 rpm"), ("Firing order", ORDER), ("Official fuel use", "11.2 to 12.1 L/100 km · WLTP cycle")],
  lab=[("Crankshaft", "cyl", [("8", "Cross-plane"), ("v8f", "Flat-plane (GT350)")]), ("Forced induction", "turbo", [("aucune", "None"), ("compresseur", "Supercharger (GT500)")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read=f"Setup: cross-plane V8 · firing order {ORDER} · naturally aspirated · stock exhaust",
  note="Isometric view · Stock Ford Coyote 5.0 (Mustang GT)", idle=(650, "650 rpm", 7000),
  why_title="Why people love it",
  why=[("The sound", "The V8 rumble", "With a cross-plane crank, each bank gets its combustions at uneven intervals. That is what gives the deep, rolling sound of the American V8."),
       ("The revs", "Up to 7,500 rpm", "Its four camshafts and 32 valves let it rev high. The redline went from 6,500 rpm on the old 5.0 to 7,000, then 7,500 from 2018."),
       ("The progress", "From 412 to 500 hp", "With no turbo and about the same displacement: 412 hp in 2011, 460 in 2018, 500 for the 2024 Mustang Dark Horse (US figures).")],
  gripes=[("The tick after an oil change", "A typewriter noise at idle once the engine is warm. Ford tells dealers it is \"an operating characteristic\" of the 5.0, harmless, and that no repair should be attempted. Ford does not give the cause."),
          ("Oil on the F-150s", "On 2018-2020 F-150 pickups, Ford acknowledged abnormal oil use and changed the software and the dipstick. A lawsuit is still pending in Michigan: in December 2026, the judge had yet to decide whether it can go ahead as a class action. No such bulletin was found for the Mustang."),
          ("Thirsty", "Between 11.2 and 12.1 L/100 km in Europe for the 2018 Mustang. Car and Driver saw 18 mpg with the Dark Horse, the thirstiest of the range according to the magazine."),
          ("A few recalls", "The main one: in 2025, a fuel pump that could fail and stall the engine, on some 2021-2022 Mustang 5.0s."),
          ("The manual gearbox, not the engine", "Complaints about early Mustangs' manual gearbox led to a US investigation, closed with no recall. The engine was not involved.")],
  timeline=[("2009", "On December 28, Ford announces the 2011 Mustang GT's new 5.0: 412 hp and a 7,000 rpm redline."),
            ("2010", "The 5.0 arrives in the F-150 pickup, tuned for towing. The Mustang Boss 302 is unveiled in August."),
            ("2015", "New Mustang, sold in Europe for the first time: 421 PS. The Shelby GT350's flat-plane cousin comes out the same year."),
            ("2018", "Third generation: displacement goes to 5,038 cc, two injectors per cylinder, 7,500 rpm."),
            ("2019", "The Shelby GT500 gets a 5.2-liter supercharged cousin: 760 hp."),
            ("2022", "On December 15, Ford announces the fourth generation, with two throttle bodies: 480 hp, and 500 hp for the Dark Horse.")],
  sources=[(CTR, "Ford Performance — 2011-2019 technical reference"), (A50SC, "Ford Racing — 2011 engine sheet"), (A50NAB, "Ford Performance — 2018 engine sheet"), (G4, "Ford — fourth-generation engine"), (F09, "Ford — 5.0 announcement, 2009 (copy)"), (F150, "Ford — the F-150, 2010 (copy)"), (BOSS, "Ford — the Boss 302 (copy)"),
           (GT350, "Ford — the Shelby GT350" + AA), (F17, "Ford — the 2018 Mustang GT" + AA), (GT500, "Ford — the Shelby GT500" + AA), (F22, "Ford — the 2024 Mustang" + AA), (FEU15, "Ford of Europe — arrival in Europe" + AA), (FEU18, "Ford of Europe — 2018 data" + AA), (FEU22, "Ford of Europe — 2022 data" + AA), (ADAC, "ADAC — Mustang GT data (German)"),
           (TICK, "Ford — note on the tick, 2024 (NHTSA)"), (OIL, "Ford — F-150 oil bulletin (NHTSA)"), (LYMAN, "CourtListener — Lyman v. Ford"), (R455, "NHTSA — recall 25V-455"), (W16, "WardsAuto — the GT350's 5.2"), (CD, "Car and Driver — 2024 Mustang"), (HAL, "Haltech — the Coyote")],
  facts=[("A name from the lobby", "During development, the engineers walked every day past a Coyote Indianapolis racing V8 on display in the lobby. Ford says nothing more about the name.", F09, "Ford — 5.0 announcement, 2009 (copy)"),
         ("Two injectors per cylinder", "Since 2018, each cylinder has one injector in the intake port and another straight into the chamber. Compression goes from 11 to 12.", F17, "Ford — the 2018 Mustang GT" + AA),
         ("Cylinders without liners", "Since 2018, the inside of the cylinders is coated with a layer of sprayed metal, a technique taken from the Shelby GT350.", CTR, "Ford Performance — technical reference"),
         ("Two throttles since 2024", "The fourth generation breathes through two 80 mm throttle bodies, a first in its class according to Ford.", F22, "Ford — the 2024 Mustang" + AA),
         ("Pipes just for the sound", "The Boss 302 had two side exhaust outlets. According to Ford, they let through very little gas, but a lot of sound.", BOSS, "Ford — the Boss 302 (copy)"),
         ("6 hp from the exhaust", "In 2024 the Mustang GT goes from 480 to 486 hp with the optional active-valve exhaust.", F22, "Ford — the 2024 Mustang" + AA),
         ("Tuned for towing", "In the 2011 F-150, the same engine had lower compression, 10.5 instead of 11, to avoid knock while towing.", F150, "Ford — the F-150, 2010 (copy)"),
         ("Built in Canada", "According to Ford, the 5.0 is made at the Essex plant in Windsor, Ontario. It says so in the 2010 F-150 announcement.", F150, "Ford — the F-150, 2010 (copy)"),
         ("The hand-signed cousin", "The GT350's flat-plane 5.2-liter was built by two people, who signed it. Almost no part is shared with other Ford V8s.", W16, "WardsAuto — the GT350's 5.2"),
         ("An upside-down supercharger", "On the GT500, the supercharger sits upside down in the engine's V, to keep the weight as low as possible. Try it above.", GT500, "Ford — the Shelby GT500" + AA)],
  papers_lead="No scientific paper by Ford covers the Coyote itself. Here are the closest: its technologies and its racing ancestor.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Eight combustions every two turns, one per quarter turn. With the cross-plane crank, each bank gets them unevenly: the V8 rumble.",
         "admission": "A large plastic manifold in the middle of the V. Since 2024, two throttle bodies instead of one.",
         "distribution": "Four chain-driven camshafts, 32 valves and variable timing on every camshaft.",
         "turbos": "No turbo. Try the Shelby GT500's supercharger under \"Modify the engine\".",
         "echappement": "One manifold on the outside of each bank. Also try the GT350's flat-plane crank: the sound turns high and even."}),
}

PARTS = {
"fr": dict(seen={
    "vilebrequin": "forgé et croisé, pour le grondement typique du V8.",
    "bloc": "en aluminium. Depuis 2018, l'intérieur des cylindres est recouvert de métal projeté au lieu d'une chemise.",
    "injecteur": "deux par cylindre depuis 2018 : un dans l'admission, un dans la chambre.",
    "arbre-a-cames": "quatre arbres, deux par culasse, chacun avec son calage variable."},
  terms=[("Injection directe ou indirecte", "Double injection", "Deux injecteurs par cylindre : un dans le conduit d'admission, un dans la chambre. Le moteur choisit selon la charge. Ford l'utilise sur le Coyote depuis 2018."),
    ("Swap", "Moteur en caisse (crate engine)", "Un moteur neuf vendu seul par le constructeur, prêt à être monté dans une autre voiture. Ford en vend plusieurs versions du Coyote."),
    ("Rappel et campagne constructeur", "Bulletin technique (TSB)", "Une note du constructeur aux garages : comment reconnaître et réparer un problème connu. Ce n'est pas un rappel, la réparation n'est pas forcément gratuite.")]),
"en": dict(seen={
    "crankshaft": "forged and cross-plane, for the typical V8 rumble.",
    "block": "aluminium. Since 2018, the inside of the cylinders is coated with sprayed metal instead of a liner.",
    "injector": "two per cylinder since 2018: one in the intake, one in the chamber.",
    "camshaft": "four camshafts, two per head, each with its own variable timing."},
  terms=[("Direct or port injection", "Dual injection", "Two injectors per cylinder: one in the intake port, one in the chamber. The engine chooses depending on load. Ford has used it on the Coyote since 2018."),
    ("Engine swap", "Crate engine", "A new engine sold on its own by the maker, ready to be fitted to another car. Ford sells several versions of the Coyote."),
    ("Recall and service campaign", "Technical service bulletin (TSB)", "A note from the maker to dealers: how to recognize and fix a known problem. It is not a recall, and the repair is not necessarily free.")]),
}
