# BMW S54 (E46 M3). Facts checked 13 Dec 2026 (BMW press kits, training modules and service bulletins; no Wikipedia).
# Not shown because unsourced: idle speed, engine weight, end date of the Z4 M, EPA figures. Rod bearings: BMW "service action", NOT a recall.
TEMPLATE, SLUG = "lfa", "s54"
FORBIDDEN = ["LFA", "1LR", "Lexus", "Yamaha", "V10", "Toyota", "Sango", "lfa.html", 'data-v="10"']
KIT = "https://newsroom.bmwgroup.com/emea/de-at/der-neue-bmw-m3-de-at"
US = "http://www.unofficialbmw.com/images/E46%20M3%20press%20release.pdf"
TR = "https://www.billswebspace.com/MS54B32TrainingModule.pdf"
DME = "http://www.unofficialbmw.com/images/m3engineelectronic2.pdf"
CSL = "https://www.press.bmwgroup.com/usa/article/detail/T0022168EN_US/press-kit-for-bmw-m3-csl-at-the-geneva-motor-show-2003?language=en_US"
M20 = "https://newsroom.bmwgroup.com/americas/en-ca/twenty-years-of-the-bmw-m3-en-ca"
M40 = "https://newsroom.bmwgroup.com/americas/the-bmw-m-story-40-years-bmw-m-gmbh"
Z4 = "https://newsroom.bmwgroup.com/apac/the-new-bmw-z4-m-roadster-the-new-bmw-z4-roadster"
KITZ = "https://newsroom.bmwgroup.com/emea/fr/le-coupe-bmw-z4-m-possede-desormais-son-kit-competition"
AW = "https://www.press.bmwgroup.com/usa/article/detail/T0020624EN_US/bmw-group-wins-three-international-engine-of-the-year-awards?language=en_US"
S1 = "https://fiabauto.fr/wp-content/uploads/2025/07/BMW_M3_E46_SIB_110203.pdf"
S2 = "http://www.siwilson.com/BMW/Service_bulletins/S54%20Bearing%20shell%20Service%20Bulletin.pdf"
OIL = "https://www.bmwz8.us/pdf/Z8_Engine_Oil_Check.pdf"
NHTSA = "https://api.nhtsa.gov/recalls/recallsByVehicle?make=bmw&model=m3&modelYear=2002"
AMS = "https://www.auto-motor-und-sport.de/test/bmw-m3-im-supertest-die-fantastischen-vier-bmw-m3-generationen/"
EVO = "https://www.evo.co.uk/bmw/m3/208551/bmw-m3-csl-e46-2003-2004-review-munichs-answer-to-the-porsche-911-gt3"
BEIS = "https://beisansystems.com/s54-vanos-procedure-e46-m3/"
PAPERS = [("https://doi.org/10.1007/BF03227078", "Der neue Hochleistungsmotor für den BMW M3", "H. Vögele, H. Himmel, R. Scherer · MTZ 62(1), 2001 (allemand / German)",
           "Le moteur présenté par l'équipe qui l'a conçu.", "The engine presented by the team that designed it."),
          ("https://doi.org/10.1007/BF03227326", "Die Abgasanlage des neuen BMW M3", "C. Eichmüller, G. Hofstetter, W. Willeke, P. Gauchel · MTZ 62(3), 2001 (allemand / German)",
           "Son échappement, du collecteur au silencieux.", "Its exhaust system."),
          ("https://doi.org/10.1007/BF03224312", "Neues Sportcoupé M3 von BMW", "Biermann, Friedmann, Gehrig et al. · ATZ 102(10), 2000 (allemand / German)",
           "La voiture entière.", "The whole car."),
          ("https://doi.org/10.4271/2001-01-1428", "Sounddesign - the BMW Inline Six-Cylinder Engine in Different Vehicle Applications", "U. Lindner, A. Mueller · SAE 2001-01-1428, 2001",
           "Comment BMW règle le son de ses 6 cylindres de série. L'article ne porte pas sur le S54.", "How BMW tunes the sound of its regular six-cylinders. It is not about the S54 itself.")]
PAPERS[1] = PAPERS[1][:3] + ("Le système d'échappement de la voiture.", "The car's exhaust system.")

C = {
"fr": dict(
  engine="s54", maker="BMW", name="S54", num="13", years="BMW M · à partir de 2000", title="BMW S54 (M3 E46)",
  desc="Le BMW S54 de la M3 E46 éclaté pièce par pièce : 6 cylindres en ligne, six papillons, 343 ch et 8 000 tr/min sans turbo. Ses forces, ses coussinets de bielle et son son.",
  sub="6 cylindres en ligne · 3,2 L · atmosphérique · six papillons",
  intro="Le 6 cylindres de la M3 E46. Pas de turbo : il tire sa force de ses tours, jusqu'à 8 000 par minute, avec un papillon pour chaque cylindre. Ses pistons vont presque aussi vite que ceux d'une Formule 1 de l'époque. Il a aussi un point faible célèbre, ses coussinets de bielle, expliqué plus bas.",
  spec_title="343 ch · M3 2000 (Europe)",
  specs=[("Architecture", "6 en ligne, 24 s."), ("Cylindrée", "3 246 cm³"), ("Alésage × course", "87 × 91 mm"), ("Compression", "11,5 : 1"), ("Puissance", "343 ch à 7 900 tr/min"),
         ("Couple", "365 N·m à 4 900 tr/min"), ("Régime maximal", "8 000 tr/min"), ("Ordre d'allumage", "1-5-3-6-2-4"), ("Consommation officielle", "11,9 L/100 km · M3 coupé, cycle européen")],
  lab=[("Nombre de cylindres", "cyl", [("6", "6"), ("4", "4")]), ("Suralimentation", "turbo", [("aucune", "Aucune"), ("simple", "Gros turbo")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 6 en ligne · ordre d'allumage 1-5-3-6-2-4 · atmosphérique · échappement d'origine",
  note="Vue isométrique · BMW S54 d'origine (M3 E46)", idle=(850, "850 tr/min", 7800),
  why_title="Pourquoi il reste une référence",
  why=[("La vitesse", "24 mètres par seconde", "C'est la vitesse moyenne de ses pistons à 8 000 tr/min. Dans une Formule 1 de l'époque, c'était environ 25, d'après BMW."),
       ("L'admission", "Un papillon par cylindre", "Six papillons tout près des soupapes, ouverts en un dixième de seconde environ par un moteur électrique. L'air répond tout de suite au pied droit, et on l'entend."),
       ("Les titres", "Six années de suite", "De 2001 à 2006, il est élu meilleur moteur de sa catégorie aux International Engine of the Year. En 2001, il remporte aussi le titre général.")],
  gripes=[("Les coussinets de bielle", "Ces fines pièces entre la bielle et le vilebrequin pouvaient s'user trop vite et détruire le moteur. BMW a lancé deux campagnes de remplacement aux États-Unis : la seconde vise les M3 construites du 12 février 2001 au 22 mai 2003. La garantie de ces pièces y est passée à 6 ans ou 100 000 miles. Ce n'est pas un rappel officiel : le registre américain n'en montre aucun pour ce moteur."),
          ("Le VANOS", "Le système qui décale les arbres à cames a une pompe entraînée par deux petites pattes de métal. Elles peuvent casser, d'après Beisan Systems, un spécialiste qui vend aussi la réparation. Nous n'avons pas trouvé de document BMW sur ce défaut."),
          ("Des soupapes à régler", "Pas de rattrapage automatique du jeu : il faut le faire contrôler, au plus tard tous les 40 000 km selon BMW."),
          ("La boîte SMG", "Cette boîte robotisée, en option sur la M3 et obligatoire sur la CSL, est jugée trop lente. Evo y voit le vrai point faible de la CSL."),
          ("Il boit, de l'essence et de l'huile", "17,8 L/100 km en ville selon BMW. La marque prévient aussi que ses moteurs M peuvent consommer un peu plus d'huile que les autres, et demande de contrôler le niveau à chaque plein.")],
  timeline=[("2000", "BMW présente la M3 E46 et son nouveau moteur en septembre. Les ventes commencent vers la fin de l'année."),
            ("2001", "Il est élu moteur de l'année, toutes catégories. Il passe aussi sous le capot des M roadster et M coupé de la série Z3."),
            ("2001", "BMW court en Amérique avec la M3 GTR. Attention : elle utilise un V8 de 4 litres, pas le S54."),
            ("2003", "La M3 CSL arrive, allégée et portée à 360 ch. Elle boucle le Nürburgring en 7 min 50 s. 1 383 voitures sont construites et vendues en quelques mois."),
            ("2004", "Aux États-Unis, BMW lance la seconde campagne sur les coussinets de bielle."),
            ("2006", "Les Z4 M reçoivent le S54. BMW propose aussi une Z4 M de course, à environ 400 ch."),
            ("2006", "La M3 E46 s'arrête en été, après plus de 85 000 voitures."),
            ("2007", "La M3 suivante passe au V8.")],
  sources=[(KIT, "BMW — dossier de presse M3 (2000, allemand)"), (CSL, "BMW — dossier de presse M3 CSL (2003)"), (M20, "BMW — les 20 ans de la M3"), (M40, "BMW — 40 ans de BMW M"), (AW, "BMW — prix du moteur de l'année"),
           (Z4, "BMW — Z4 M Roadster"), (KITZ, "BMW — Z4 M de course (2006)"), (TR, "BMW — cours de formation S54 (copie hébergée par un tiers)"), (DME, "BMW — cours sur le calculateur (copie hébergée par un tiers)"),
           (US, "BMW — communiqué américain (copie hébergée par un tiers)"), (S1, "BMW — première campagne coussinets (copie hébergée par un tiers)"), (S2, "BMW — seconde campagne coussinets (copie hébergée par un tiers)"),
           (OIL, "BMW — contrôle de l'huile (copie hébergée par un tiers)"), (NHTSA, "NHTSA — registre des rappels"), (AMS, "auto motor und sport — quatre générations de M3 (allemand)"), (EVO, "Evo — essai de la M3 CSL"), (BEIS, "Beisan Systems — VANOS du S54")],
  facts=[("Un compte-tours qui protège le moteur", "Moteur froid, des témoins orange s'allument à partir de 4 000 tr/min. Ils s'éteignent un par un, tous les 500 tours, à mesure que l'huile chauffe. Le compte-tours de cette page fait pareil, en accéléré.", KIT, "BMW — dossier de presse M3 (2000, allemand)"),
         ("Deux aspirations d'huile", "Le moteur est penché de 30 degrés. Dans les longs virages à gauche, l'huile resterait bloquée à l'avant : une seconde pompe la renvoie vers la réserve principale.", KIT, "BMW — dossier de presse M3 (2000, allemand)"),
         ("En fonte, et c'est voulu", "BMW a étudié un bloc en aluminium, puis gardé la fonte. Sans chemises, les gros cylindres tiennent dans un bloc qui ne s'allonge pas.", US, "BMW — communiqué américain (copie hébergée par un tiers)"),
         ("Un logiciel de Formule 1", "La forme des six trompettes d'admission a été calculée avec le programme de simulation de l'équipe de Formule 1 de BMW.", KIT, "BMW — dossier de presse M3 (2000, allemand)"),
         ("Un échappement formé à l'eau", "Ses deux collecteurs en inox sont mis en forme par de l'eau sous très haute pression. Leur paroi ne fait qu'un millimètre.", US, "BMW — communiqué américain (copie hébergée par un tiers)"),
         ("Presque rien en commun", "Par rapport au moteur précédent, BMW n'a gardé qu'une poignée de pièces, comme un joint de carter et un tendeur de courroie.", M20, "BMW — les 20 ans de la M3"),
         ("Des pièces 30 % plus légères", "De petits linguets remplacent les poussoirs au-dessus des soupapes. Le régime maximal passe ainsi de 7 600 à 8 000 tr/min.", KIT, "BMW — dossier de presse M3 (2000, allemand)"),
         ("La CSL respire autrement", "Une grosse boîte à air en carbone et un trou de 9 cm dans le pare-chocs. Elle n'a plus de débitmètre : le calculateur déduit lui-même la quantité d'air.", CSL, "BMW — dossier de presse M3 CSL (2003)"),
         ("Testé à fond", "Des essais de 40 000 km à pleine charge sur le circuit de Miramas, en France, et 8 000 km sur le Nürburgring.", KIT, "BMW — dossier de presse M3 (2000, allemand)")],
  papers_lead="Deux articles portent sur ce moteur et son échappement, un sur la voiture, un sur le son des 6 cylindres BMW. Titres en langue originale, textes payants.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Six combustions tous les deux tours, une tous les tiers de tour : un son lisse en bas, métallique en haut.",
         "admission": "Six papillons, un par cylindre : c'est l'aspiration rauque qu'on entend quand on ouvre en grand.",
         "distribution": "Deux arbres à cames entraînés par une chaîne double, et 24 soupapes sans rattrapage automatique du jeu.",
         "turbos": "Aucun : le S54 est atmosphérique. Le gros turbo de « Modifier le moteur » est une transformation de préparateur, BMW ne l'a jamais vendu ainsi.",
         "echappement": "Deux collecteurs en inox, trois cylindres chacun, avec des tubes de longueur égale."}),
"en": dict(
  engine="s54", maker="BMW", name="S54", num="13", years="BMW M · from 2000", title="BMW S54 (E46 M3)",
  desc="The E46 M3's BMW S54 exploded piece by piece: inline-six, six throttles, 343 PS and 8,000 rpm with no turbo. Its strengths, its rod bearings and its sound.",
  sub="Inline-6 · 3.2 L · naturally aspirated · six throttles",
  intro="The E46 M3's six-cylinder. No turbo: its strength comes from revs, up to 8,000 rpm, with one throttle for each cylinder. Its pistons move almost as fast as those of a Formula 1 car of the time. It also has a famous weak point, its rod bearings, explained below.",
  spec_title="343 PS · 2000 M3 (Europe)",
  specs=[("Layout", "Inline-6, 24 v."), ("Displacement", "3,246 cc"), ("Bore × stroke", "87 × 91 mm"), ("Compression", "11.5 : 1"), ("Power", "343 PS (338 hp) at 7,900 rpm"),
         ("Torque", "365 N·m at 4,900 rpm"), ("Maximum engine speed", "8,000 rpm"), ("Firing order", "1-5-3-6-2-4"), ("Official fuel use", "11.9 L/100 km · M3 coupe, European cycle")],
  lab=[("Number of cylinders", "cyl", [("6", "6"), ("4", "4")]), ("Forced induction", "turbo", [("aucune", "None"), ("simple", "Big turbo")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: inline-6 · firing order 1-5-3-6-2-4 · naturally aspirated · stock exhaust",
  note="Isometric view · Stock BMW S54 (E46 M3)", idle=(850, "850 rpm", 7800),
  why_title="Why it is still a benchmark",
  why=[("Speed", "24 meters per second", "That is the average speed of its pistons at 8,000 rpm. In a Formula 1 car of the time it was about 25, according to BMW."),
       ("The intake", "One throttle per cylinder", "Six throttles right next to the valves, opened in about a tenth of a second by an electric motor. The air answers your right foot at once, and you can hear it."),
       ("The titles", "Six years in a row", "From 2001 to 2006 it won its class at the International Engine of the Year awards. In 2001 it took the overall title too.")],
  gripes=[("The rod bearings", "These thin parts between the connecting rod and the crankshaft could wear out early and destroy the engine. BMW ran two replacement campaigns in the US: the second covers M3s built from February 12, 2001 to May 22, 2003. The US warranty on these parts was extended to 6 years or 100,000 miles. It is not an official recall: the US register shows none for this engine."),
          ("The VANOS", "The system that shifts the camshafts has a pump driven by two small metal tabs. They can break, according to Beisan Systems, a specialist that also sells the repair. We found no BMW document about this fault."),
          ("Valves that need adjusting", "Nothing takes up the valve clearance automatically: it has to be checked, at least every 40,000 km (25,000 miles) according to BMW."),
          ("The SMG gearbox", "This automated gearbox, optional on the M3 and the only choice on the CSL, is considered too slow. Evo calls it the CSL's real weak point."),
          ("Thirsty, for fuel and for oil", "17.8 L/100 km in town by BMW's own figures. BMW also warns that its M engines may use slightly more oil than the others, and asks owners to check the level at every fill-up.")],
  timeline=[("2000", "BMW presents the E46 M3 and its new engine in September. Sales start towards the end of the year."),
            ("2001", "It is named engine of the year, all classes combined. It also goes into the Z3-based M roadster and M coupe."),
            ("2001", "BMW races the M3 GTR in America. Careful: that car uses a 4-liter V8, not the S54."),
            ("2003", "The M3 CSL arrives, lighter and raised to 360 PS. It laps the Nürburgring in 7 min 50 s. 1,383 cars are built, and sold within a few months."),
            ("2004", "In the US, BMW launches the second rod-bearing campaign."),
            ("2006", "The Z4 M cars get the S54. BMW also offers a racing Z4 M with about 400 PS."),
            ("2006", "The E46 M3 ends in the summer, after more than 85,000 cars."),
            ("2007", "The next M3 switches to a V8.")],
  sources=[(KIT, "BMW — M3 press kit (2000, German)"), (CSL, "BMW — M3 CSL press kit (2003)"), (M20, "BMW — 20 years of the M3"), (M40, "BMW — 40 years of BMW M"), (AW, "BMW — engine of the year awards"),
           (Z4, "BMW — Z4 M Roadster"), (KITZ, "BMW — racing Z4 M (2006, French)"), (TR, "BMW — S54 training module (third-party copy)"), (DME, "BMW — engine computer training module (third-party copy)"),
           (US, "BMW — US press release (third-party copy)"), (S1, "BMW — first bearing campaign (third-party copy)"), (S2, "BMW — second bearing campaign (third-party copy)"),
           (OIL, "BMW — oil level check (third-party copy)"), (NHTSA, "NHTSA — recall register"), (AMS, "auto motor und sport — four M3 generations (German)"), (EVO, "Evo — M3 CSL review"), (BEIS, "Beisan Systems — S54 VANOS")],
  facts=[("A rev counter that protects the engine", "With a cold engine, orange lights come on from 4,000 rpm. They go out one by one, every 500 rpm, as the oil warms up. The rev counter on this page does the same, sped up.", KIT, "BMW — M3 press kit (2000, German)"),
         ("Two oil pickups", "The engine leans 30 degrees. In long left-hand bends the oil would stay trapped at the front: a second pump sends it back to the main reserve.", KIT, "BMW — M3 press kit (2000, German)"),
         ("Cast iron, on purpose", "BMW studied an aluminium block, then kept cast iron. With no liners, the big cylinders fit in a block that doesn't get any longer.", US, "BMW — US press release (third-party copy)"),
         ("Formula 1 software", "The shape of the six intake trumpets was worked out with the simulation program of BMW's Formula 1 team.", KIT, "BMW — M3 press kit (2000, German)"),
         ("An exhaust shaped by water", "Its two stainless steel manifolds are formed by water under very high pressure. Their walls are just one millimeter thick.", US, "BMW — US press release (third-party copy)"),
         ("Almost nothing in common", "BMW kept only a handful of parts from the previous engine, such as a sump gasket and a belt tensioner.", M20, "BMW — 20 years of the M3"),
         ("Parts 30% lighter", "Small finger followers replace the bucket tappets above the valves. That raised maximum engine speed from 7,600 to 8,000 rpm.", KIT, "BMW — M3 press kit (2000, German)"),
         ("The CSL breathes differently", "A big carbon airbox and a 9 cm hole in the bumper. It has no air-flow meter any more: the computer works out the amount of air by itself.", CSL, "BMW — M3 CSL press kit (2003)"),
         ("Tested flat out", "Runs of 40,000 km at full load at the Miramas track in France, and 8,000 km on the Nürburgring.", KIT, "BMW — M3 press kit (2000, German)")],
  papers_lead="Two papers are about this engine and its exhaust, one about the car, one about the sound of BMW sixes. Original-language titles, paywalled.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Six combustions every two turns, one every third of a turn: smooth at low revs, metallic at the top.",
         "admission": "Six throttles, one per cylinder: this is the hoarse intake roar you hear at full throttle.",
         "distribution": "Two camshafts driven by a double chain, and 24 valves with no automatic clearance adjustment.",
         "turbos": "None: the S54 is naturally aspirated. The big turbo in \"Modify the engine\" is a tuner's conversion, BMW never sold it that way.",
         "echappement": "Two stainless steel manifolds, three cylinders each, with equal-length pipes."}),
}
