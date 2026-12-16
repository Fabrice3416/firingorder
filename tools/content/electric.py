# Vocabulary added with the hybrid and electric page (tools/build-electric.py). Run once: python3 tools/add-parts.py electric
SLUG = "hybride"
C = {"fr": {"name": ""}, "en": {"name": ""}}
PARTS = {
"fr": dict(seen={}, terms=[
  ("Hybride léger", "Onduleur", "Le boîtier électronique qui transforme le courant continu de la batterie en courant alternatif pour le moteur électrique, et règle sa vitesse et sa force. Il produit le sifflement aigu des voitures électriques."),
  ("Onduleur", "Freinage régénératif", "Quand on lève le pied, le moteur électrique devient générateur : il freine la voiture et recharge la batterie au lieu de perdre l'énergie en chaleur."),
  ("Freinage régénératif", "Son piéton (AVAS)", "Le son qu'une hybride ou une électrique doit émettre à petite vitesse pour être entendue des piétons. En Europe, jusqu'à environ 20 km/h et en marche arrière.")]),
"en": dict(seen={}, terms=[
  ("Mild hybrid", "Inverter", "The electronic box that turns the battery's direct current into alternating current for the electric motor, and controls its speed and force. It makes the high-pitched whistle of electric cars."),
  ("Inverter", "Regenerative braking", "When you lift off, the electric motor becomes a generator: it slows the car and recharges the battery instead of wasting the energy as heat."),
  ("Regenerative braking", "Pedestrian sound (AVAS)", "The sound a hybrid or electric car must make at low speed so pedestrians can hear it. In Europe, up to about 20 km/h and in reverse.")]),
}
