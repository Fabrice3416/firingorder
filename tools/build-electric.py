#!/usr/bin/env python3
"""Build the hybrid and electric page: fr/hybride.html and en/hybrid.html (with the driving lab, assets/page-electric.js).
Facts checked 16 Dec 2026 (research/electric.md): US DOE (AFDC, fueleconomy.gov archived), EPA, EU Regulation 540/2014 and 2017/1576,
FMVSS 141, makers' newsrooms (Toyota, Honda, Nissan, Tesla, Porsche, BMW, Mazda), FIA, IEA, papers.
Not stated because unsourced or unread: UN R138 figures (e.g. "75 dB"), one regenerative-braking share, Toyota "30 million", Tourbillon specs.
The EU 2035 rule was being renegotiated that week: the text gives its status on 16 Dec 2026. Re-check when it changes.
Run, then stamp-assets.py.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda t: re.sub(r"(?<=\d) (?=\d{3}\b)", " ", html.escape(t, quote=False))
link = lambda u, t: f'<a href="{html.escape(u)}" rel="noopener">{e(t)}</a>'
W = "https://web.archive.org/web/"
AF = "https://afdc.energy.gov/"
HEV, PHEV, EVW, FC, PROP, CHG = AF + "vehicles/electric-basics-hev", AF + "vehicles/electric-basics-phev", AF + "vehicles/how-do-all-electric-cars-work", AF + "vehicles/how-do-fuel-cell-electric-cars-work", AF + "fuels/properties", AF + "fuels/electricity-stations"
FEG = W + "20260103080051/https://www.fueleconomy.gov/feg/atv.shtml"
FEE = W + "20260101134848/https://www.fueleconomy.gov/feg/atv-ev.shtml"
EPA = "https://www.epa.gov/greenvehicles/fuel-economy-and-ev-range-testing"
FMVSS = "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.141"
EU540 = W + "20250924094448/https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A32014R0540"
EU1576 = "https://www.legislation.gov.uk/eur/2017/1576/annex/adopted"
EP23 = "https://www.europarl.europa.eu/news/en/press-room/20230210IPR74715/fit-for-55-zero-co2-emissions-for-new-cars-and-vans-in-2035"
TRIMIS = "https://trimis.ec.europa.eu/news/automotive-package"
ELTV = "https://www.electrive.com/2026/12/15/eu-parliament-to-permit-new-combustion-engine-vehicles-post-2035/"
EP7 = "https://www.europarl.europa.eu/news/en/press-room/20231207IPR15740/euro-7-deal-on-new-eu-rules-to-reduce-road-transport-emissions"
TOY97M, TOY97, TOY03, TOY16, TOY20 = "https://global.toyota/en/detail/7889139", "https://global.toyota/en/detail/7905316", "https://global.toyota/en/detail/220017", "https://global.toyota/en/detail/14384561", "https://global.toyota/en/company/profile/production-sales-figures/202202.html"
HONDA = "https://global.honda/en/newsroom/worldnews/1999/4990906c.html"
LEAF = "https://global.nissannews.com/en/releases/101203-01-e"
TSLA = "https://digitalassets.tesla.com/tesla-contents/image/upload/IR/Q2_2012_Shareholder_Letter_Final"
PHUB = "https://newsroom.porsche.com/en_AU/2024/history/porsche-wheel-hub-motor-development-electric-vehicle-38160.html"
PMOT = "https://newsroom.porsche.com/it_CH/2021/innovation/porsche-electric-motors-taycan-high-voltage-christophorus-398-23809.html"
PSOUND = "https://newsroom.porsche.com/es_ES/producto/taycan/es-porsche-taycan-sonido-21366.html"
PMY27 = "https://newsroom.porsche.com/en/2026/products/porsche-model-year-innovations-taycan-42641.html"
P911 = "https://newsroom.porsche.com/en_AE/2024/products/porsche-new-911-world-premiere-hybrid-36322.html"
BMW = "https://www.press.bmwgroup.com/global/article/detail/T0331949EN"
MAZDA = "https://newsroom.mazda.com/en/publicity/release/2023/202301/230113a.html"
FIA14 = "https://www.fia.com/sites/default/files/news/files/FIA-leaflet-2014-A5-light.pdf"
F126 = "https://www.formula1.com/en/latest/article/fia-world-motor-sport-council-approves-power-unit-regulations-for.495Jt6I1pAAsytVVYjz2Z5"
MS17 = "https://www.motorsport.com/f1/news/mercedes-f1-engine-hits-new-benchmark-on-dyno-952330/"
IEA = "https://www.iea.org/reports/global-ev-outlook-2026/executive-summary"
ELEK = "https://electrek.co/2018/02/27/tesla-model-3-motor-designer-permanent-magnet-motor/"
PAPERS = [("https://doi.org/10.1016/j.trf.2010.11.007", "A pilot study of pedestrians with visual impairments detecting traffic gaps and surges containing hybrid vehicles", "R. Wall Emerson, K. Naghshineh, J. Hapeman, W. Wiener · Transportation Research Part F 14(2), 2011",
           "Des piétons aveugles ont du mal à entendre arriver une hybride à petite vitesse : la raison d'être du son obligatoire. Gratuit (PMC).", "Blind pedestrians struggle to hear a hybrid coming at low speed: the reason for the required sound. Free (PMC)."),
          ("https://doi.org/10.1177/00368504211005224", "Recent progress in battery electric vehicle noise, vibration, and harshness", "X. Hua, A. Thomas, K. Shultis · Science Progress 104(1), 2021",
           "Pourquoi une voiture électrique siffle : moteur, engrenages et onduleur. Gratuit.", "Why an electric car whines: motor, gears and inverter. Free."),
          ("https://doi.org/10.1016/j.triboint.2019.03.024", "The impact of tribology on energy use and CO2 emission globally and in combustion engine and electric cars", "K. Holmberg, A. Erdemir · Tribology International 135, 2019",
           "Où part l'énergie dans une voiture thermique et dans une électrique. Copie gratuite sur OSTI.", "Where the energy goes in a combustion car and in an electric one. Free copy on OSTI."),
          ("https://doi.org/10.4271/2004-01-0064", "Development of New-Generation Hybrid System THS II", "K. Muta, M. Yamazaki, J. Tokieda (Toyota) · SAE 2004-01-0064, 2004",
           "Le système hybride de la deuxième Prius, par Toyota. Payant.", "The second Prius's hybrid system, by Toyota. Paywalled.")]

T = {
"fr": dict(file="hybride.html", other="../en/hybrid.html", parts="pieces.html", nav="Navigation principale", navs=("Moteurs", "Les pièces", "Le son"),
  title="Hybride et électrique : ce qui change", desc="Hybride léger, hybride rechargeable, électrique : ce qui change par rapport au moteur à essence, avec une démo à écouter, le son artificiel imposé par la loi et les chiffres vérifiés.",
  eyebrow="Au-delà des pistons", h1="Hybride et électrique : <em>ce qui change</em>",
  lead="Une voiture électrique n'a ni pistons, ni soupapes, ni boîte à plusieurs rapports. Une hybride garde son moteur à essence, mais lui confie moins de travail. Essayez les trois voitures ci-dessous avec le même accélérateur, puis lisez ce qui change vraiment.",
  lab_t="Trois voitures, un accélérateur", start="Démarrer", gas="Accélérateur", gas_hint="Appuyez sur la barre : plus à droite, plus de puissance. Relâchez pour lever le pied : l'hybride et l'électrique rechargent alors leur batterie.",
  cars=(("petrol", "Thermique"), ("hybrid", "Hybride"), ("electric", "Électrique")), avas="Son piéton (obligatoire)",
  reads=("Vitesse", "Moteur électrique", "Moteur à essence", "Batterie"), nodes=("Essence", "Moteur", "Générateur", "Batterie", "Moteur élec.", "Roues"),
  lab_note="Démonstration simplifiée : les sons sont calculés en direct, pas enregistrés, et les chiffres de la voiture sont approximatifs.",
  kinds_t="Les familles, de la plus thermique à la plus électrique",
  kinds=[("Hybride léger", "Un petit moteur électrique aide le moteur à essence et permet de couper le moteur aux feux. Il ne peut pas faire avancer la voiture seul. Le Ford 1.0 EcoBoost en a eu une version 48 volts.", HEV),
         ("Hybride classique", "Batterie et moteur électrique plus gros : la voiture peut rouler à l'électricité sur de courtes distances, à petite vitesse. On ne la branche pas : elle se recharge en freinant et grâce au moteur.", HEV),
         ("Hybride à répartition de puissance", "Le système de la Prius : un train d'engrenages planétaire partage la force du moteur entre les roues et un générateur. L'ensemble remplace la boîte de vitesses. C'est ce que simule le mode Hybride plus haut.", TOY97M),
         ("Hybride rechargeable", "Une batterie plus grande qu'on recharge sur une prise : de quelques dizaines à une centaine de kilomètres à l'électricité. Jamais branchée, elle consomme à peu près comme une hybride classique.", PHEV),
         ("Prolongateur d'autonomie", "Le moteur à essence ne touche jamais les roues : il ne fait que produire de l'électricité. Mazda a ramené ainsi son moteur rotatif en 2023.", MAZDA),
         ("Électrique", "Seulement un moteur électrique et une grosse batterie, rechargée sur une prise. Pas de réservoir, pas de pot d'échappement.", EVW),
         ("Hydrogène (pile à combustible)", "Un moteur électrique, alimenté par une pile qui fabrique l'électricité à partir d'hydrogène, avec une petite batterie en plus.", FC)],
  eff_t="Où part l'énergie", eff_bars=(("Voiture à essence", "12 à 30 %", 0.21), ("Voiture électrique", "60 à 73 %", 0.66)),
  eff_txt="Selon le département américain de l'énergie, une voiture à essence n'utilise que 12 à 30 % de l'énergie de son carburant pour avancer : le reste part surtout en chaleur. Une voiture électrique envoie 60 à 73 % de l'énergie de sa batterie aux roues. Le meilleur moteur à essence de série annonce 41 %, selon Toyota, et seulement dans sa version hybride.",
  eff_src=(FEG, "fueleconomy.gov — voitures à essence (copie archivée)", FEE, "fueleconomy.gov — voitures électriques (copie archivée)", TOY16, "Toyota — moteur Dynamic Force (2016)"),
  motor_t="Le moteur électrique",
  motor=[("Tout le couple dès l'arrêt", "La force maximale est disponible dès le démarrage, sans attendre que le moteur prenne des tours. D'où les départs très vifs."),
         ("Pas de boîte à rapports", "Le moteur tourne très vite, jusqu'à 16 000 tr/min sur une Porsche Taycan : un seul rapport de réduction suffit le plus souvent. La Taycan est une exception, avec deux rapports à l'arrière."),
         ("Des aimants, le plus souvent", "La plupart des voitures utilisent un moteur synchrone à aimants permanents, comme la Prius dès 1997. Le moteur à induction, sans aimants, est moins cher mais chauffe plus vite, selon Porsche."),
         ("L'onduleur", "La batterie donne du courant continu. L'onduleur le transforme en courant alternatif et règle la vitesse et la force du moteur. C'est lui qui produit le petit sifflement aigu.")],
  motor_src=(PMOT, "Porsche — les moteurs électriques expliqués", TOY97, "Toyota — lancement de la Prius (1997)", EVW, "Département américain de l'énergie — la voiture électrique"),
  sound_t="Le son : du silence imposé au son inventé",
  sound=[("Pourquoi elle siffle", "Sans moteur à explosions pour le couvrir, on entend le moteur électrique, les engrenages et l'onduleur. Le sifflement monte avec la vitesse : c'est ce que vous entendez dans la démo."),
         ("Un son obligatoire en Europe", "Depuis le 1er juillet 2019 pour les nouveaux modèles, et le 1er juillet 2021 pour toutes les voitures neuves, hybrides et électriques doivent émettre un son du démarrage jusqu'à environ 20 km/h, et en marche arrière. La loi demande un son « semblable » à celui d'un moteur thermique."),
         ("Et aux États-Unis", "Le son est exigé même à l'arrêt quand une vitesse est engagée, et jusqu'à 30 km/h environ, pour toutes les voitures fabriquées depuis le 1er mars 2021. Toutes les voitures d'un même modèle et d'une même finition doivent avoir le même son."),
         ("Des sons composés", "BMW a fait composer les sons de ses voitures électriques par Hans Zimmer, le compositeur de films. Porsche propose un « son sport électrique », et même, pour 2027, huit faux rapports de boîte sur la Taycan.")],
  sound_src=(EU540, "Règlement européen 540/2014 (copie archivée)", EU1576, "Règlement européen 2017/1576, annexe sur le son", FMVSS, "Règle américaine FMVSS 141", BMW, "BMW — Hans Zimmer (2021)", PMY27, "Porsche — Taycan 2027", PAPERS[1][0], "Hua et al. 2021 — le bruit des voitures électriques"),
  batt_t="La batterie",
  batt="Un litre d'essence contient environ 8,9 kWh d'énergie. Une batterie du même volume en contient environ sept fois moins, selon le département américain de l'énergie. Mais comme la voiture électrique gaspille beaucoup moins, l'écart d'autonomie est bien plus petit. En Europe, la norme Euro 7 exige qu'une batterie garde au moins 80 % de sa capacité pendant 5 ans ou 100 000 km.",
  batt_src=(PROP, "Département américain de l'énergie — comparaison des carburants", EPA, "EPA — énergie d'un gallon d'essence", EP7, "Parlement européen — Euro 7 (2023)"),
  ours_t="Nos moteurs et l'électricité",
  ours=[("ecoboost", "Ford 1.0 EcoBoost", "Il existe en version hybride légère 48 volts."),
        ("20b", "Mazda rotatif", "Le moteur rotatif revient en 2023 dans la MX-30, mais seulement pour produire de l'électricité."),
        ("mezger", "Porsche 6 à plat", "Pas le Mezger lui-même, mais un cousin : depuis 2024, la 911 Carrera GTS a un 6 à plat hybride."),
        ("13b-rew", "Mazda 13B-REW", "Le moteur électrique d'une Porsche Taycan tourne jusqu'à 16 000 tr/min : deux fois plus vite que la zone rouge de ce rotatif.")],
  ours_src=(MAZDA, "Mazda — MX-30 R-EV (2023)", P911, "Porsche — 911 T-Hybrid (2024)", PMOT, "Porsche — les moteurs électriques expliqués"),
  tl_t="Repères",
  timeline=[("1900", "Le 14 avril, la Lohner-Porsche électrique est présentée à Paris. Porsche conçoit aussi une version hybride, la première hybride qui fonctionne selon la marque."),
            ("1997", "La Toyota Prius est vendue au Japon à partir du 10 décembre : la première hybride produite en grande série."),
            ("1999", "La Honda Insight hybride arrive le 1er novembre."),
            ("2010", "La Nissan Leaf électrique est vendue à partir du 20 décembre."),
            ("2012", "Les premières Tesla Model S sont livrées le 22 juin."),
            ("2014", "La Formule 1 passe aux moteurs hybrides : un V6 turbo de 1,6 litre et 120 kW électriques."),
            ("2022", "Fin février, Toyota a vendu 20 millions de voitures électrifiées depuis 1997."),
            ("2025", "Plus de 20 millions de voitures électriques et hybrides rechargeables vendues dans le monde, un quart des voitures neuves selon l'Agence internationale de l'énergie."),
            ("2026", "La Formule 1 donne jusqu'à 350 kW à la partie électrique, presque la moitié de la puissance.")],
  tl_src=(PHUB, "Porsche — la Lohner-Porsche", TOY97, "Toyota — la Prius (1997)", HONDA, "Honda — l'Insight (1999)", LEAF, "Nissan — la Leaf (2010)", TSLA, "Tesla — lettre aux actionnaires, 2e trimestre 2012", FIA14, "FIA — moteurs de 2014", TOY20, "Toyota — ventes, février 2022", IEA, "AIE — Global EV Outlook 2026", F126, "Formule 1 — moteurs de 2026"),
  law_t="2035 : ce que dit la loi (au 16 décembre 2026)",
  law="Ce n'est pas une interdiction du moteur à essence en tant que telle : la loi européenne en vigueur demande que les voitures neuves vendues en 2035 émettent en moyenne 100 % de CO2 en moins qu'en 2021. En décembre 2025, la Commission a proposé de ramener l'objectif à 90 %. Le 15 décembre 2026, le Parlement a voté pour 95 %, avec des compensations possibles. Les États membres doivent encore donner leur avis : la règle finale n'est pas fixée.",
  law_src=(EP23, "Parlement européen — la règle de 2035 (2023)", TRIMIS, "Commission européenne — proposition de 2025", ELTV, "electrive — le vote du 15 décembre 2026"),
  facts_t="Ce qu'on sait moins",
  facts=[("La Prius de 1997 avait déjà tout", "Un moteur à aimants permanents et une transmission faite d'un seul train planétaire.", TOY97M, "Toyota — le système hybride (1997)"),
         ("Plus de 50 % en Formule 1", "En 2017, le groupe hybride de Mercedes a dépassé 50 % de rendement au banc d'essai. C'est tout le système avec la récupération de chaleur, pas un moteur de route.", MS17, "Motorsport.com — Mercedes (2017)"),
         ("1 kg d'hydrogène", "Il contient à peu près autant d'énergie qu'un gallon d'essence, soit 3,8 litres.", PROP, "Département américain de l'énergie — comparaison des carburants"),
         ("12 000 N·m, vraiment ?", "Le chiffre de la Taycan est mesuré aux roues, après la démultiplication. Ses moteurs donnent 440 et 610 N·m.", PMOT, "Porsche — les moteurs électriques expliqués"),
         ("800 volts, venus du Mans", "La Taycan a été la première voiture à passer à 800 volts, une technique de la Porsche 919 Hybrid de course.", PMOT, "Porsche — les moteurs électriques expliqués"),
         ("Tesla a changé d'avis", "Les premières Model S avaient un moteur à induction. La Model 3 est passée aux aimants permanents.", ELEK, "Electrek — le moteur de la Model 3 (2018)")],
  papers_t="Pour aller plus loin", papers_lead="Deux articles sur le son, un sur le rendement, un sur l'hybride de Toyota. Les trois premiers sont gratuits.",
  sources_t="Sources : ", cta="Les mots techniques (onduleur, hybride léger, freinage régénératif…) sont aussi expliqués sur la page", cta_link="Les pièces"),
"en": dict(file="hybrid.html", other="../fr/hybride.html", parts="parts.html", nav="Main navigation", navs=("Engines", "The parts", "The sound"),
  title="Hybrid and electric: what changes", desc="Mild hybrid, plug-in hybrid, electric: what changes compared with a petrol engine, with a demo to listen to, the artificial sound required by law and checked figures.",
  eyebrow="Beyond pistons", h1="Hybrid and electric: <em>what changes</em>",
  lead="An electric car has no pistons, no valves and no multi-speed gearbox. A hybrid keeps its petrol engine, but gives it less work. Try the three cars below with the same throttle, then read what really changes.",
  lab_t="Three cars, one throttle", start="Start", gas="Throttle", gas_hint="Press the bar: further right, more power. Release to lift off: the hybrid and the electric car then recharge their battery.",
  cars=(("petrol", "Petrol"), ("hybrid", "Hybrid"), ("electric", "Electric")), avas="Pedestrian sound (required)",
  reads=("Speed", "Electric motor", "Petrol engine", "Battery"), nodes=("Fuel", "Engine", "Generator", "Battery", "E-motor", "Wheels"),
  lab_note="Simplified demo: the sounds are computed live, not recorded, and the car's figures are approximate.",
  kinds_t="The families, from most petrol to most electric",
  kinds=[("Mild hybrid", "A small electric motor helps the petrol engine and lets it switch off at the lights. It cannot move the car on its own. The Ford 1.0 EcoBoost has had a 48-volt version.", HEV),
         ("Full hybrid", "Bigger battery and motor: the car can run on electricity for short distances, at low speed. You don't plug it in: it charges itself when braking and from the engine.", HEV),
         ("Power-split hybrid", "The Prius system: a planetary gear set shares the engine's force between the wheels and a generator. The whole thing replaces the gearbox. That is what the Hybrid mode above simulates.", TOY97M),
         ("Plug-in hybrid", "A bigger battery you charge from a socket: from a few dozen to about a hundred kilometers on electricity. Never plugged in, it uses about as much fuel as a normal hybrid.", PHEV),
         ("Range extender", "The petrol engine never drives the wheels: it only makes electricity. That is how Mazda brought its rotary engine back in 2023.", MAZDA),
         ("Electric", "Only an electric motor and a big battery, charged from a socket. No fuel tank, no exhaust pipe.", EVW),
         ("Hydrogen (fuel cell)", "An electric motor fed by a cell that makes electricity from hydrogen, plus a small battery.", FC)],
  eff_t="Where the energy goes", eff_bars=(("Petrol car", "12 to 30%", 0.21), ("Electric car", "60 to 73%", 0.66)),
  eff_txt="According to the US Department of Energy, a petrol car uses only 12 to 30% of its fuel's energy to move: the rest is lost, mostly as heat. An electric car sends 60 to 73% of its battery's energy to the wheels. The best production petrol engine claims 41%, according to Toyota, and only in its hybrid version.",
  eff_src=(FEG, "fueleconomy.gov — petrol cars (archived copy)", FEE, "fueleconomy.gov — electric cars (archived copy)", TOY16, "Toyota — Dynamic Force engine (2016)"),
  motor_t="The electric motor",
  motor=[("All the torque from standstill", "Maximum force is there from the very start, with no wait for the revs to build. Hence the very quick launches."),
         ("No multi-speed gearbox", "The motor spins very fast, up to 16,000 rpm in a Porsche Taycan: a single reduction gear is usually enough. The Taycan is an exception, with two gears at the rear."),
         ("Usually magnets", "Most cars use a permanent-magnet synchronous motor, as the Prius did in 1997. The induction motor, with no magnets, is cheaper but overheats more easily, according to Porsche."),
         ("The inverter", "The battery supplies direct current. The inverter turns it into alternating current and controls the motor's speed and force. It makes the thin high-pitched whistle.")],
  motor_src=(PMOT, "Porsche — electric motors explained", TOY97, "Toyota — Prius launch (1997)", EVW, "US Department of Energy — the electric car"),
  sound_t="Sound: from enforced silence to designed sound",
  sound=[("Why it whines", "With no combustion engine to cover them, you hear the electric motor, the gears and the inverter. The whine rises with speed: that is what you hear in the demo."),
         ("A required sound in Europe", "Since 1 July 2019 for new models, and 1 July 2021 for all new cars, hybrids and electric cars must make a sound from start-up to about 20 km/h, and in reverse. The law asks for a sound \"similar\" to a combustion engine's."),
         ("And in the US", "The sound is required even at standstill with a gear engaged, and up to about 30 km/h, on all cars made since 1 March 2021. Every car of the same model and trim must have the same sound."),
         ("Composed sounds", "BMW had its electric cars' sounds composed by Hans Zimmer, the film composer. Porsche offers an \"Electric Sport Sound\" and, for 2027, even eight simulated gears in the Taycan.")],
  sound_src=(EU540, "EU Regulation 540/2014 (archived copy)", EU1576, "EU Regulation 2017/1576, sound annex", FMVSS, "US rule FMVSS 141", BMW, "BMW — Hans Zimmer (2021)", PMY27, "Porsche — 2027 Taycan", PAPERS[1][0], "Hua et al. 2021 — electric car noise"),
  batt_t="The battery",
  batt="A liter of petrol holds about 8.9 kWh of energy. A battery of the same volume holds about seven times less, according to the US Department of Energy. But because the electric car wastes far less, the range gap is much smaller. In Europe, the Euro 7 standard requires a battery to keep at least 80% of its capacity for 5 years or 100,000 km.",
  batt_src=(PROP, "US Department of Energy — fuel properties", EPA, "EPA — energy in a gallon of petrol", EP7, "European Parliament — Euro 7 (2023)"),
  ours_t="Our engines and electricity",
  ours=[("ecoboost", "Ford 1.0 EcoBoost", "It comes as a 48-volt mild hybrid."),
        ("20b", "Mazda rotary", "The rotary engine came back in 2023 in the MX-30, but only to make electricity."),
        ("mezger", "Porsche flat-six", "Not the Mezger itself, but a cousin: since 2024 the 911 Carrera GTS has a hybrid flat-six."),
        ("13b-rew", "Mazda 13B-REW", "A Porsche Taycan's electric motor spins up to 16,000 rpm: twice as fast as this rotary's redline.")],
  ours_src=(MAZDA, "Mazda — MX-30 R-EV (2023)", P911, "Porsche — 911 T-Hybrid (2024)", PMOT, "Porsche — electric motors explained"),
  tl_t="Milestones",
  timeline=[("1900", "On April 14, the electric Lohner-Porsche is shown in Paris. Porsche also designs a hybrid version, the first working hybrid according to the brand."),
            ("1997", "The Toyota Prius goes on sale in Japan on December 10: the first mass-produced hybrid."),
            ("1999", "The Honda Insight hybrid arrives on November 1."),
            ("2010", "The electric Nissan Leaf goes on sale on December 20."),
            ("2012", "The first Tesla Model S cars are delivered on June 22."),
            ("2014", "Formula 1 switches to hybrid engines: a 1.6-liter turbo V6 and 120 kW of electric power."),
            ("2022", "By the end of February, Toyota has sold 20 million electrified cars since 1997."),
            ("2025", "More than 20 million electric and plug-in hybrid cars sold worldwide, a quarter of new cars according to the International Energy Agency."),
            ("2026", "Formula 1 gives up to 350 kW to the electric side, nearly half the power.")],
  tl_src=(PHUB, "Porsche — the Lohner-Porsche", TOY97, "Toyota — the Prius (1997)", HONDA, "Honda — the Insight (1999)", LEAF, "Nissan — the Leaf (2010)", TSLA, "Tesla — Q2 2012 shareholder letter", FIA14, "FIA — 2014 power units", TOY20, "Toyota — sales, February 2022", IEA, "IEA — Global EV Outlook 2026", F126, "Formula 1 — 2026 power units"),
  law_t="2035: what the law says (as of 16 December 2026)",
  law="It is not a ban on petrol engines as such: the EU law in force asks that new cars sold in 2035 emit on average 100% less CO2 than in 2021. In December 2025 the Commission proposed lowering the target to 90%. On 15 December 2026 the Parliament voted for 95%, with possible offsets. The member states still have to give their view: the final rule is not settled.",
  law_src=(EP23, "European Parliament — the 2035 rule (2023)", TRIMIS, "European Commission — 2025 proposal", ELTV, "electrive — the vote of 15 December 2026"),
  facts_t="Lesser-known facts",
  facts=[("The 1997 Prius already had it all", "A permanent-magnet motor and a transmission made of a single planetary gear set.", TOY97M, "Toyota — the hybrid system (1997)"),
         ("Over 50% in Formula 1", "In 2017, Mercedes's hybrid power unit passed 50% efficiency on the test bench. That is the whole system with heat recovery, not a road engine.", MS17, "Motorsport.com — Mercedes (2017)"),
         ("1 kg of hydrogen", "It holds about as much energy as a gallon (3.8 liters) of petrol.", PROP, "US Department of Energy — fuel properties"),
         ("12,000 N·m, really?", "The Taycan's figure is measured at the wheels, after the gearing. Its motors give 440 and 610 N·m.", PMOT, "Porsche — electric motors explained"),
         ("800 volts, from Le Mans", "The Taycan was the first car to go to 800 volts, a technology from the Porsche 919 Hybrid race car.", PMOT, "Porsche — electric motors explained"),
         ("Tesla changed its mind", "The first Model S had an induction motor. The Model 3 moved to permanent magnets.", ELEK, "Electrek — the Model 3 motor (2018)")],
  papers_t="Further reading", papers_lead="Two papers on sound, one on efficiency, one on Toyota's hybrid. The first three are free.",
  sources_t="Sources: ", cta="The technical words (inverter, mild hybrid, regenerative braking…) are also explained on the page", cta_link="The parts"),
}


def srcs(t, pairs):
    return f'<p class="sources">{t["sources_t"]}' + " · ".join(link(pairs[i], pairs[i + 1]) for i in range(0, len(pairs), 2)) + "</p>"


def diagram(t):
    n = t["nodes"]
    node = lambda cls, x, y, w, label: f'<g class="node {cls}"><rect x="{x}" y="{y}" width="{w}" height="34"/><text x="{x + w / 2}" y="{y + 22}">{e(label)}</text></g>'
    return f'''<svg class="ev-diagram" viewBox="0 0 400 230" role="img" aria-label="{e(t["lab_t"])}">
      <path data-flow="tank" d="M92 37 H132"/>
      <path data-flow="ice" d="M232 37 H300 V96"/>
      <path data-flow="gen" d="M182 54 V86"/>
      <path data-flow="batt" d="M92 187 H132"/>
      <path data-flow="motor" d="M232 187 H300 V132"/>
      <path data-flow="gen" d="M182 120 V170"/>
      {node("n-tank", 8, 20, 84, n[0])}{node("n-ice", 132, 20, 100, n[1])}{node("n-gen", 132, 86, 100, n[2])}
      {node("n-batt", 8, 170, 84, n[3])}{node("n-motor", 132, 170, 100, n[4])}{node("n-wheels", 262, 96, 80, n[5])}
    </svg>'''


for lang, t in T.items():
    s = open(os.path.join(ROOT, lang, "mentions-legales.html" if lang == "fr" else "legal.html"), encoding="utf-8").read()
    head = s[:s.index("<header")].replace('<meta name="robots" content="noindex, follow">\n', "")
    head = re.sub(r"<title>.*?</title>", f"<title>{e(t['title'])} — Firing Order</title>", head)
    head = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m[1] + e(t["title"]) + " — Firing Order", head)
    for p in ('name="description"', 'property="og:description"'):
        head = re.sub("(" + p + r' content=")[^"]*', lambda m: m[1] + html.escape(t["desc"]), head)
    head = head.replace("https://firingorder.dev-dynamics.org/fr/mentions-legales.html", "https://firingorder.dev-dynamics.org/fr/hybride.html")
    head = head.replace("https://firingorder.dev-dynamics.org/en/legal.html", "https://firingorder.dev-dynamics.org/en/hybrid.html")
    home = "index.html#moteurs" if lang == "fr" else "index.html#engines"
    fr_href, en_href = ("hybride.html", "../en/hybrid.html") if lang == "fr" else ("../fr/hybride.html", "hybrid.html")
    header = (f'<header class="bar">\n  <a class="mark" href="index.html">Firing<span>/</span>Order</a>\n'
              f'  <nav class="nav" aria-label="{t["nav"]}"><a href="{home}">{t["navs"][0]}</a><a href="{t["parts"]}">{t["navs"][1]}</a><a href="index.html#{"son" if lang == "fr" else "sound"}">{t["navs"][2]}</a></nav>\n'
              f'  <div class="lang"><a href="{fr_href}"{" aria-current=\"true\"" if lang == "fr" else ""} hreflang="fr">FR</a><a href="{en_href}"{" aria-current=\"true\"" if lang == "en" else ""} hreflang="en">EN</a></div>\n</header>\n')
    foot = s[s.index("<footer"):]
    scripts = '<script src="../assets/engine-audio.js"></script>\n<script src="../assets/page-electric.js"></script>\n'
    foot = foot.replace("</body>", scripts + "</body>")
    cars = "".join(f'<button type="button" data-car="{k}" aria-pressed="{"true" if k == "electric" else "false"}">{e(v)}</button>' for k, v in t["cars"])
    r = t["reads"]
    card = lambda items: "\n".join(f'    <div><h3 style="margin:10px 0">{e(h)}</h3><p>{e(p)}</p></div>' for h, p in items)
    kinds = "\n".join(f'      <li><b>{e(h)}</b><span>{e(p)} {link(u, "→")}</span></li>' for h, p, u in t["kinds"])
    bars = "".join(f'<div class="eff-row"><span>{e(a)}</span><div class="eff-bar" style="--v:{v}"><b>{e(b)}</b></div></div>' for a, b, v in t["eff_bars"])
    ours = "\n".join(f'      <li><b><a href="{slug}.html">{e(name)}</a></b><span>{e(txt)}</span></li>' for slug, name, txt in t["ours"])
    tl = "\n".join(f'        <li><span class="year">{y}</span><p>{e(x)}</p></li>' for y, x in t["timeline"])
    facts = "".join(f'      <li><b>{e(b)}</b><span>{e(x)} ' + f'<a class="src" href="{html.escape(u)}" rel="noopener">{e(l)}</a></span></li>\n' for b, x, u, l in t["facts"])
    papers = "".join(f'      <li>{link(u, ti)}<span class="meta">{e(m)}</span><span class="what">{e(fr if lang == "fr" else en)}</span></li>\n' for u, ti, m, fr, en in PAPERS)
    body = f'''<main>
<section class="section names-head">
  <div class="eyebrow">{t["eyebrow"]}</div>
  <h1 style="margin:14px 0 18px">{t["h1"]}</h1>
  <p class="names-lead">{e(t["lead"])}</p>
</section>

<section class="section" style="padding-top:0" id="demo">
  <h2 style="margin:0 0 24px">{e(t["lab_t"])}</h2>
  <div class="ev-lab" id="ev-lab" data-mode="electric">
    <div class="ev-left">
      <div class="seg ev-cars" role="group" aria-label="{e(t["lab_t"])}">{cars}</div>
      {diagram(t)}
      <p class="ev-flow" id="ev-flow" aria-live="polite"></p>
    </div>
    <div class="ev-right">
      <button type="button" class="btn" id="ev-start">{t["start"]}</button>
      <div id="ev-gas" class="pedal" role="slider" tabindex="0" aria-label="{t["gas"]}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-valuetext="0 %"><span class="pedal-fill"></span><span class="pedal-txt">{t["gas"]}</span><span class="pedal-pct">0 %</span></div>
      <p class="pedal-hint">{e(t["gas_hint"])}</p>
      <div class="ev-reads"><span>{r[0]}</span><b id="ev-speed">0 km/h</b><span>{r[1]}</span><b id="ev-motor">—</b><span>{r[2]}</span><b id="ev-engine">—</b></div>
      <div><span class="ev-reads">{r[3]}</span><div class="ev-soc" id="ev-soc"><span>60 %</span></div></div>
      <button type="button" class="btn ghost" id="ev-avas" aria-pressed="true">{e(t["avas"])}</button>
      <p class="ev-note" id="ev-note"></p>
      <p class="ev-note">{e(t["lab_note"])}</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["kinds_t"])}</h2>
  <ol class="gripes">
{kinds}
  </ol>
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["eff_t"])}</h2>
  <div class="eff">{bars}</div>
  <p class="names-lead" style="margin-top:18px">{e(t["eff_txt"])}</p>
  {srcs(t, t["eff_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 28px">{e(t["motor_t"])}</h2>
  <div class="why why-2">
{card(t["motor"])}
  </div>
  {srcs(t, t["motor_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 28px">{e(t["sound_t"])}</h2>
  <div class="why why-2">
{card(t["sound"])}
  </div>
  {srcs(t, t["sound_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 18px">{e(t["batt_t"])}</h2>
  <p class="names-lead">{e(t["batt"])}</p>
  {srcs(t, t["batt_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["ours_t"])}</h2>
  <ul class="name-list">
{ours}
  </ul>
  {srcs(t, t["ours_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 24px">{e(t["tl_t"])}</h2>
  <ol class="timeline">
{tl}
  </ol>
  {srcs(t, t["tl_src"])}
</section>

<section class="section" style="padding-top:0">
  <h2 style="margin:0 0 18px">{e(t["law_t"])}</h2>
  <p class="names-lead">{e(t["law"])}</p>
  {srcs(t, t["law_src"])}
</section>

<section class="section" style="padding-top:0">
  <div class="more">
    <h3>{e(t["facts_t"])}</h3>
    <ul>
{facts}    </ul>
  </div>
  <div class="papers">
    <h3>{e(t["papers_t"])}</h3>
    <p class="lead">{e(t["papers_lead"])}</p>
    <ol>
{papers}    </ol>
  </div>
  <p class="names-note">{e(t["cta"])} <a href="{t["parts"]}">{e(t["cta_link"])}</a>.</p>
</section>
</main>

'''
    open(os.path.join(ROOT, lang, t["file"]), "w", encoding="utf-8").write(head + "<body>\n\n" + header + "\n" + body + foot)
    print("written", lang + "/" + t["file"])

p = os.path.join(ROOT, "sitemap.xml")
s = open(p, encoding="utf-8").read()
if "/fr/hybride.html" not in s:
    U = ("https://firingorder.dev-dynamics.org/fr/hybride.html", "https://firingorder.dev-dynamics.org/en/hybrid.html")
    alt = "".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>\n' for h, u in (("fr", U[0]), ("en", U[1]), ("x-default", U[1])))
    open(p, "w", encoding="utf-8").write(s.replace("</urlset>", "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-16</lastmod>\n{alt}  </url>\n" for u in U) + "</urlset>"))
    print("sitemap updated")
