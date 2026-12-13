# Ford 1.0 EcoBoost. Facts checked 13 Dec 2026 (Ford documents, NHTSA, FIA; no Wikipedia).
# To re-check from time to time: NHTSA investigation EA26004 on the timing belt (open in Dec 2026, not a recall).
TEMPLATE, SLUG = "tdi", "ecoboost"
FORBIDDEN = ["1.9 TDI", " TDI", "Volkswagen", "Golf", "Octavia", "Audi", "tdi.html", 'data-v="d4"']
SDSU = "https://ophelia.sdsu.edu:8443/ford/"
SPEC = "https://www.newtonnet.co.uk/fiesta/Ford%201L%20Ecoboost%20Tech%20Specs%20EU%20(2012).pdf"
GVA = SDSU + "09-03-2012/news-center/press-releases-detail/pr-ford-focus-10litre-ecoboost-the-36129.html"
CRA = SDSU + "06-03-2012/news-center/press-releases-detail/pr-ford-plans-to-more-than-triple-36481.html"
IEY = SDSU + "12-30-2012/news-center/press-releases-detail/pr-ford26rsquos-10liter-ecoboost-wins-36658.html"
INDIA = SDSU + "09-29-2013/news-center/press-releases-detail/pr-allnew-fuelefficient-10litre-ford-35790.html"
US = "https://prnewswire.com/news-releases/2014-ford-fiesta-with-new-10-liter-ecoboost-engine-sets-new-benchmark-for-fuel-efficiency-power-230097721.html"
WARDS = "https://www.wardsauto.com/news/archive-wards-ford-s-3-cyl-ecoboost-delivers-the-goods/784942/"
WTEST = "https://www.wardsauto.com/test-drives-new-vehicles/ford-s-triple-play-scores-with-fiesta"
REC = "https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V905-7969.PDF"
EA = "https://static.nhtsa.gov/odi/inv/2026/INOA-EA26004-16563.pdf"
PIPE = "https://paultan.org/2018/10/02/ford-to-offer-uk-customers-affected-by-1-0-litre-ecoboost-engine-failures-full-refund-on-repairs"
EPA = "https://www.automotive-fleet.com/news/ford-lowers-fuel-ratings-for-six-vehicles"
FIA = "https://FIA.com/sites/default/files/category_b_2.pdf"
RING = "https://evo.co.uk/ford/focus/12720/ford-ecoboost-racer-sets-ring-time"
TE = "https://www.transportengineer.org.uk/transport-engineer-news/fords-1-0-litre-ecoboost-wins-international-engine-of-the-year/62240"
DEAC = "https://www.autocarpro.in/news-international/ford-litre-ecoboost-engine-fuel-saving-cylinder-deactivation-22760"
MH = "https://de.motor1.com/news/392601/ford-puma-48-volt-mildhybridsystem/"
FIESTA = "https://www.irishtimes.com/business/2023/07/07/ford-brings-down-the-curtain-on-the-fiesta/"
EVO = "https://www.evo.co.uk/ford/focus/7111/ford-focus-10-ecoboost-review"
PAPERS = [("https://doi.org/10.1007/s38313-016-0132-0", "Cylinder Deactivation for Three-cylinder Engines", "K. Küpper, J. Linsel, B. Pingen, C. Weber · MTZ worldwide 77(12), 2016",
           "Comment couper un cylindre sur trois quand le moteur travaille peu.", "How to switch off one cylinder of three when the engine has little to do."),
          ("https://doi.org/10.4271/2016-01-2160", "The Effects of Cylinder Deactivation on the Thermal Behaviour and Performance of a Three Cylinder Spark Ignition Engine", "A. Bech, P. J. Shayler, M. McGhee · SAE Int. J. Engines 9(4), 2016",
           "Ce que la coupure d'un cylindre change dans un 3 cylindres turbo de 1 litre (marque non précisée).", "What switching off a cylinder changes in a 1-liter turbo three-cylinder (make not stated)."),
          ("https://doi.org/10.1007/bf03226940", "Cylinder head with integrated exhaust manifold for downsizing concepts", "K. Kuhlbach, J. Mehring, D. Borrmann, R. Friedfeldt · MTZ worldwide 70(4), 2009",
           "Le collecteur d'échappement moulé dans la culasse, une solution reprise sur ce moteur.", "The exhaust manifold cast into the head, a solution this engine uses."),
          ("https://doi.org/10.4271/2017-24-0065", "A Study on Charge Motion Requirements for a Class-Leading GTDI Engine", "H. Ruhland, T. Lorenz, J. Dunstheimer, A. Breuer, M. Khosravi (Ford) · SAE 2017-24-0065, 2017",
           "Une étude de Ford sur le mouvement de l'air dans les cylindres d'un moteur turbo à injection directe.", "A Ford study of how the air moves inside the cylinders of a turbo direct-injection engine."),
          ("https://doi.org/10.4271/2021-01-1023", "Idle Vibration Robustness Analysis of An I3 Engine Without Balance Shaft", "C. Teng, K. Zhao, D. Shi, L. Shen (Geely) · SAE 2021-01-1023, 2021",
           "Un autre constructeur face au même problème : les vibrations d'un 3 cylindres sans arbre d'équilibrage.", "Another maker facing the same problem: the vibration of a three-cylinder with no balance shaft.")]

C = {
"fr": dict(
  engine="ecoboost", maker="Ford", name="1.0 EcoBoost", num="11", years="Ford · à partir de 2012", title="Ford 1.0 EcoBoost",
  desc="Le Ford 1.0 EcoBoost éclaté pièce par pièce : 3 cylindres, 1 litre, un petit turbo à 248 000 tr/min et 125 ch. Ses atouts, ses problèmes connus et son son.",
  sub="3 cylindres en ligne · 1,0 L · turbo · injection directe",
  intro="Le petit moteur des Focus et des Fiesta. Trois cylindres et un litre, dans un bloc qui tient sur une feuille A4 selon Ford, mais 125 ch grâce à un turbo minuscule. Élu trois fois moteur de l'année, il est aussi connu pour des problèmes sérieux, expliqués plus bas. Le premier 3 cylindres du site.",
  spec_title="125 ch · Focus 2012",
  specs=[("Architecture", "3 en ligne, 12 s."), ("Cylindrée", "999 cm³"), ("Alésage × course", "71,9 × 82,0 mm"), ("Compression", "10,0 : 1"), ("Puissance", "125 ch à 6 000 tr/min"),
         ("Couple", "170 N·m de 1 400 à 4 500 tr/min (200 par moments)"), ("Alimentation", "injection directe, turbo"), ("Consommation officielle", "5,0 L/100 km · Focus 2012, cycle européen")],
  lab=[("Nombre de cylindres", "cyl", [("3", "3"), ("4", "4")]), ("Suralimentation", "turbo", [("petit", "Petit turbo"), ("aucune", "Aucune")]),
       ("Échappement", "exhaust", [("origine", "Origine"), ("sport", "Sport"), ("droit", "Droit")])],
  lab_read="Configuration : 3 en ligne · ordre d'allumage une explosion tous les deux tiers de tour · petit turbo · échappement d'origine",
  note="Vue isométrique · Ford 1.0 EcoBoost 125 ch d'origine", idle=(850, "850 tr/min", 6000),
  why_title="Pourquoi on en a tant parlé",
  why=[("La taille", "Un bloc sur une feuille A4", "Trois cylindres au lieu de quatre, c'est moins de pièces qui frottent, donc moins de carburant perdu. L'objectif de Ford : les performances d'un 1,6 litre avec un moteur de 1 litre."),
       ("Le turbo", "248 000 tr/min", "Sa turbine est si petite et si légère qu'elle se lance presque tout de suite. Le couple maximal est là dès 1 400 tr/min, ce qui rend la voiture facile en ville."),
       ("Les titres", "Trois années de suite", "Il est élu moteur de l'année (International Engine of the Year) en 2012, en 2013 et en 2014.")],
  gripes=[("La courroie qui baigne dans l'huile", "Aux États-Unis, les autorités enquêtent sur la courroie de distribution de 135 551 voitures : elle peut se désagréger, et ses débris bouchent l'aspiration d'huile. Les moteurs tombés en panne avaient en moyenne 70 000 miles (113 000 km), loin des 150 000 prévus. Ford a ramené son remplacement à 100 000 miles ou 6 ans, partout dans le monde, sur les versions concernées. En décembre 2026, c'est encore une enquête, pas un rappel."),
          ("Le rappel de la pompe à huile", "En 2023, Ford rappelle 139 730 Focus et EcoSport à boîte automatique aux États-Unis : la petite courroie de la pompe à huile, ou son tendeur, peut casser, et le moteur perd sa pression d'huile."),
          ("Le tuyau de liquide de refroidissement", "Au Royaume-Uni, sur des Focus dont le moteur date de fin 2011 à fin 2013, un tuyau pouvait lâcher et le moteur surchauffer. Ford a lancé une campagne de remplacement en 2015, puis s'est engagé en 2018 à payer toute la réparation dans ses garages."),
          ("Une consommation corrigée", "Aux États-Unis, Ford a dû revoir à la baisse les chiffres officiels de la Fiesta 1.0 en 2014 : 36 mpg en moyenne (6,5 L/100 km) au lieu de 37."),
          ("Un 3 cylindres vibre", "Les trois pistons font basculer le moteur d'avant en arrière. Ford ne supprime pas ce mouvement : il le détourne vers des supports capables de l'absorber.")],
  timeline=[("2011", "La fabrication du moteur commence en novembre à Cologne, en Allemagne."),
            ("2012", "Il arrive dans la Focus. En mai, une Focus 1.0 bat 16 records FIA de sa catégorie, dont 24 heures à 171 km/h de moyenne."),
            ("2012", "Premier titre de moteur de l'année, en juin. En septembre, Ford annonce un tour du Nürburgring en 7 min 22 s avec une monoplace animée par une version préparée."),
            ("2014", "Troisième titre de moteur de l'année d'affilée."),
            ("2018", "Une version capable de couper un cylindre quand on roule doucement arrive sur le marché."),
            ("2020", "Version hybride légère 48 volts, en 125 et 155 ch."),
            ("2023", "Rappel de la pompe à huile aux États-Unis, et fin de la Fiesta en juillet."),
            ("2026", "L'enquête américaine sur la courroie de distribution passe à l'étape supérieure en juillet.")],
  sources=[(SPEC, "Ford — fiche technique Focus 1.0 EcoBoost 2012 (copie)"), (GVA, "Ford — présentation à Genève 2012 (copie)"), (CRA, "Ford — la production (copie)"), (IEY, "Ford — moteur de l'année 2012 (copie)"),
           (US, "Ford — la Fiesta 1.0 américaine (2013)"), (WARDS, "WardsAuto — le 3 cylindres expliqué par Ford"), (EA, "NHTSA — enquête EA26004 sur la courroie"), (REC, "NHTSA — rappel 23V-905"),
           (PIPE, "Paul Tan — Ford et les réparations au Royaume-Uni"), (EPA, "Automotive Fleet — les chiffres corrigés de 2014"), (FIA, "FIA — liste des records"), (RING, "Evo — le tour du Nürburgring"),
           (TE, "Transport Engineer — troisième titre"), (DEAC, "Autocar Professional — la coupure de cylindre"), (MH, "Motor1 — l'hybride léger (allemand)"), (FIESTA, "Irish Times — fin de la Fiesta")],
  facts=[("Un déséquilibre voulu", "Au lieu d'ajouter un arbre d'équilibrage, qui coûte, pèse et frotte, les ingénieurs ont déséquilibré exprès le volant moteur et la poulie avant. Les secousses passent ainsi de la verticale à l'horizontale, où les supports du moteur les absorbent.", WARDS, "WardsAuto — le 3 cylindres expliqué par Ford"),
         ("Un collecteur dans la culasse", "Le collecteur d'échappement est moulé dans la culasse. Les gaz y refroidissent avant d'atteindre le turbo, ce qui évite de gaspiller de l'essence pour les refroidir.", INDIA, "Ford — présentation technique 2012 (copie)"),
         ("De la fonte, exprès", "Le bloc est en fonte, plus lourde que l'aluminium, parce qu'il demande moins d'énergie pour chauffer : le moteur atteint plus vite sa bonne température.", INDIA, "Ford — présentation technique 2012 (copie)"),
         ("Deux circuits d'eau", "Avec deux thermostats, la culasse et le bloc sont refroidis séparément, là aussi pour chauffer plus vite au démarrage.", SPEC, "Ford — fiche technique Focus 1.0 EcoBoost 2012 (copie)"),
         ("Un vilebrequin décalé", "Le vilebrequin n'est pas exactement sous les cylindres : il est décalé de 10 mm, pour que les pistons frottent moins quand l'explosion les pousse.", WTEST, "WardsAuto — essai de 2012"),
         ("Un coup de pouce de 15 secondes", "Pied au plancher, le turbo souffle un peu plus fort pendant 15 secondes au maximum : c'est l'« overboost ». Chiffre donné pour la version américaine.", US, "Ford — la Fiesta 1.0 américaine (2013)"),
         ("Un cylindre qui s'endort", "Sur les versions à partir de 2018, le moteur coupe un cylindre en 14 millisecondes quand on roule doucement. Ford annonce jusqu'à 6 % de consommation en moins.", DEAC, "Autocar Professional — la coupure de cylindre"),
         ("La version hybride légère", "La version 48 volts remplace l'alternateur par un démarreur-générateur, qui ajoute jusqu'à 50 N·m et redémarre le moteur en 0,3 seconde.", MH, "Motor1 — l'hybride léger (allemand)"),
         ("Un ronronnement grave", "Evo décrit le bourdonnement profond et rond typique d'un 3 cylindres, mais remarquablement discret.", EVO, "Evo — essai de la Focus 1.0 (2012)")],
  papers_lead="Aucun article trouvé ne présente ce moteur précis : voici des études sur ses technologies et sur les 3 cylindres. La plupart sont payantes.",
  papers=[(u, t, m, f) for u, t, m, f, _ in PAPERS],
  sound={"explosions": "Trois combustions seulement tous les deux tours : elles sont plus espacées, d'où ce battement grave qui devient un grondement quand le régime monte.",
         "admission": "L'air aspiré, puis poussé par le petit turbo et refroidi avant d'entrer dans le moteur.",
         "distribution": "Deux arbres à cames et 12 soupapes, entraînés par une courroie qui tourne dans l'huile, plus silencieuse qu'à sec.",
         "turbos": "Un très petit turbo, qui tourne jusqu'à 248 000 tr/min : un sifflement aigu, présent dès les bas régimes.",
         "echappement": "Les mêmes explosions, transformées par la ligne d'échappement et le silencieux."}),
"en": dict(
  engine="ecoboost", maker="Ford", name="1.0 EcoBoost", num="11", years="Ford · from 2012", title="Ford 1.0 EcoBoost",
  desc="The Ford 1.0 EcoBoost exploded piece by piece: 3 cylinders, 1 liter, a tiny turbo at 248,000 rpm and 125 PS. Its strengths, its known problems and its sound.",
  sub="Inline-3 · 1.0 L · turbo · direct injection",
  intro="The small engine of the Focus and Fiesta. Three cylinders and one liter, in a block that fits on an A4 sheet of paper according to Ford, yet 125 PS thanks to a tiny turbo. Three times engine of the year, it is also known for serious problems, explained below. The site's first three-cylinder.",
  spec_title="125 PS · 2012 Focus",
  specs=[("Layout", "Inline-3, 12 v."), ("Displacement", "999 cc"), ("Bore × stroke", "71.9 × 82.0 mm"), ("Compression", "10.0 : 1"), ("Power", "125 PS at 6,000 rpm"),
         ("Torque", "170 N·m from 1,400 to 4,500 rpm (200 in bursts)"), ("Induction", "direct injection, turbo"), ("Official fuel use", "5.0 L/100 km · 2012 Focus, European cycle")],
  lab=[("Number of cylinders", "cyl", [("3", "3"), ("4", "4")]), ("Forced induction", "turbo", [("petit", "Small turbo"), ("aucune", "None")]),
       ("Exhaust", "exhaust", [("origine", "Stock"), ("sport", "Sport"), ("droit", "Straight")])],
  lab_read="Setup: inline-3 · firing order one combustion every two thirds of a turn · small turbo · stock exhaust",
  note="Isometric view · Stock Ford 1.0 EcoBoost 125 PS", idle=(850, "850 rpm", 6000),
  why_title="Why everyone talked about it",
  why=[("Size", "A block on an A4 sheet", "Three cylinders instead of four means fewer parts rubbing, so less fuel wasted. Ford's goal: the performance of a 1.6-liter from a 1-liter engine."),
       ("The turbo", "248,000 rpm", "Its turbine is so small and light that it spins up almost at once. Peak torque is there from 1,400 rpm, which makes the car easy to drive in town."),
       ("The awards", "Three years running", "It was named International Engine of the Year in 2012, 2013 and 2014.")],
  gripes=[("The belt that runs in oil", "In the US, regulators are investigating the timing belt of 135,551 cars: it can break down, and its debris clogs the oil pick-up. The engines that failed had covered 70,000 miles on average, far short of the planned 150,000. Ford has cut the replacement interval to 100,000 miles or 6 years worldwide on the versions concerned. As of December 2026 it is still an investigation, not a recall."),
          ("The oil pump recall", "In 2023 Ford recalled 139,730 automatic Focus and EcoSport models in the US: the small belt that drives the oil pump, or its tensioner, can break, and the engine loses oil pressure."),
          ("The coolant pipe", "In the UK, on Focus cars with engines built from late 2011 to late 2013, a pipe could fail and let the engine overheat. Ford launched a replacement campaign in 2015, then pledged in 2018 to pay the full repair at its dealers."),
          ("Corrected fuel figures", "In the US, Ford had to lower the official ratings of the Fiesta 1.0 in 2014: 36 mpg combined (6.5 L/100 km) instead of 37."),
          ("A three-cylinder shakes", "The three pistons rock the engine end to end. Ford doesn't remove that motion: it redirects it to mounts that can absorb it.")],
  timeline=[("2011", "Engine production starts in November in Cologne, Germany."),
            ("2012", "It arrives in the Focus. In May a Focus 1.0 breaks 16 FIA records in its class, including 24 hours at an average of 171 km/h (106 mph)."),
            ("2012", "First engine of the year title, in June. In September Ford announces a 7 min 22 s Nürburgring lap by a single-seater with a tuned version."),
            ("2014", "Third engine of the year title in a row."),
            ("2018", "A version that can switch off one cylinder in gentle driving goes on sale."),
            ("2020", "A 48-volt mild-hybrid version arrives, with 125 and 155 PS."),
            ("2023", "Oil pump recall in the US, and the end of the Fiesta in July."),
            ("2026", "The US investigation into the timing belt moves up a stage in July.")],
  sources=[(SPEC, "Ford — 2012 Focus 1.0 EcoBoost spec sheet (copy)"), (GVA, "Ford — Geneva 2012 presentation (copy)"), (CRA, "Ford — production (copy)"), (IEY, "Ford — 2012 engine of the year (copy)"),
           (US, "Ford — the US Fiesta 1.0 (2013)"), (WARDS, "WardsAuto — Ford explains the three-cylinder"), (EA, "NHTSA — timing belt investigation EA26004"), (REC, "NHTSA — recall 23V-905"),
           (PIPE, "Paul Tan — Ford and the UK repairs"), (EPA, "Automotive Fleet — the corrected 2014 figures"), (FIA, "FIA — record list"), (RING, "Evo — the Nürburgring lap"),
           (TE, "Transport Engineer — third title"), (DEAC, "Autocar Professional — cylinder deactivation"), (MH, "Motor1 — the mild hybrid (German)"), (FIESTA, "Irish Times — end of the Fiesta")],
  facts=[("Unbalanced on purpose", "Instead of adding a balance shaft, which costs, weighs and rubs, the engineers deliberately unbalanced the flywheel and the front pulley. The shaking turns from vertical to horizontal, where the engine mounts absorb it.", WARDS, "WardsAuto — Ford explains the three-cylinder"),
         ("A manifold inside the head", "The exhaust manifold is cast into the cylinder head. The gases cool down there before reaching the turbo, which avoids wasting fuel to cool them.", INDIA, "Ford — 2012 technical presentation (copy)"),
         ("Cast iron, by choice", "The block is cast iron, heavier than aluminium, because it takes less energy to warm up: the engine reaches its proper temperature sooner.", INDIA, "Ford — 2012 technical presentation (copy)"),
         ("Two water circuits", "With two thermostats, the head and the block are cooled separately, again to warm up faster after a cold start.", SPEC, "Ford — 2012 Focus 1.0 EcoBoost spec sheet (copy)"),
         ("An offset crankshaft", "The crankshaft isn't exactly below the cylinders: it is offset by 10 mm, so the pistons rub less when combustion pushes them.", WTEST, "WardsAuto — 2012 test"),
         ("A 15-second boost", "Foot to the floor, the turbo blows a little harder for up to 15 seconds: that's the \"overboost\". Figure given for the US version.", US, "Ford — the US Fiesta 1.0 (2013)"),
         ("A cylinder that naps", "On versions from 2018, the engine shuts one cylinder down in 14 milliseconds in gentle driving. Ford claims up to 6% less fuel.", DEAC, "Autocar Professional — cylinder deactivation"),
         ("The mild hybrid", "The 48-volt version swaps the alternator for a starter-generator that adds up to 50 N·m and restarts the engine in 0.3 seconds.", MH, "Motor1 — the mild hybrid (German)"),
         ("A deep hum", "Evo describes the deep, smooth hum typical of a three-cylinder, but remarkably quiet.", EVO, "Evo — Focus 1.0 review (2012)")],
  papers_lead="No paper was found that presents this exact engine: these are studies of its technology and of three-cylinders. Most are paywalled.",
  papers=[(u, t, m, en) for u, t, m, _, en in PAPERS],
  sound={"explosions": "Only three combustions every two turns: they stand further apart, hence the deep beat that turns into a growl as the revs climb.",
         "admission": "The air drawn in, then pushed by the small turbo and cooled before entering the engine.",
         "distribution": "Two camshafts and 12 valves, driven by a belt running in oil, quieter than a dry one.",
         "turbos": "A very small turbo, spinning at up to 248,000 rpm: a high whistle, there from low revs.",
         "echappement": "The same combustions, shaped by the exhaust line and the muffler."}),
}
