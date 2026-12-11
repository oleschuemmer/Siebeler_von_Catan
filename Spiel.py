from Spielfeld import Spielfeld
from Ressource import Rohstoff
import miniworlds



felder = []
plan = [
    ((2, 1), Rohstoff.Holz, 1),
    ((3, 1), Rohstoff.Lehm, 2),
    ((4, 1), Rohstoff.Weizen, 3),
    ((2, 2), Rohstoff.Wolle, 4),
    ((3, 2), Rohstoff.Erz, 5),
    ((4, 2), Rohstoff.Holz, 6),
    ((5, 2), Rohstoff.Wolle, 1),
    ((1, 3), Rohstoff.Erz, 2),
    ((2, 3), Rohstoff.Lehm, 3),
    ((3, 3), Rohstoff.Weizen, 4),
    ((4, 3), Rohstoff.Lehm, 5),
    ((5, 3), Rohstoff.Holz, 6),
    ((2, 4), Rohstoff.Erz, 1),
    ((3, 4), Rohstoff.Wueste, 2),
    ((4, 4), Rohstoff.Wolle, 3),
    ((5, 4), Rohstoff.Holz, 4),
    ((2, 5), Rohstoff.Lehm, 5),
    ((3, 5), Rohstoff.Erz, 6),
    ((4, 5), Rohstoff.Wolle, 1)
]

for position, rohstoff_art, nummer in plan:
    felder.append(Spielfeld(position, rohstoff_art, nummer))

class Kosten:
    siedlung = [Rohstoff.Holz, Rohstoff.Lehm, Rohstoff.Wolle, Rohstoff.Weizen]
    strasse = [Rohstoff.Holz, Rohstoff.Lehm]
    stadt = [Rohstoff.Erz, Rohstoff.Erz, Rohstoff.Weizen, Rohstoff.Weizen, Rohstoff.Weizen]


alle_spieler = []

darf_bauen_strasse = False
darf_bauen_stadt = False
darf_bauen_siedlung = False

spieler_am_zug = None



buttons = []

naechste_runde_button = miniworlds.Button("Nächste Runde")
naechste_runde_button.add_costume("Bilder/button_nächste_runde.png")
buttons.append(naechste_runde_button)
baue_siedlung_button = miniworlds.Button("Baue eine Siedlung")
baue_siedlung_button.add_costume("Bilder/Siedlung.jpg")
buttons.append(baue_siedlung_button)
baue_strasse_button = miniworlds.Button("Baue eine Strasse")
buttons.append(baue_strasse_button)
baue_strasse_button.add_costume("Bilder/Strasse.png")
baue_stadt_button = miniworlds.Button("Baue eine Stadt")
buttons.append(baue_stadt_button)
baue_stadt_button.add_costume("Bilder/Stadt.png")

def toolbar_buttons(welt):
    toolbar_buttons = miniworlds.Toolbar()
    toolbar_buttons.add(naechste_runde_button)
    toolbar_buttons.add(baue_siedlung_button)
    toolbar_buttons.add(baue_strasse_button)
    toolbar_buttons.add(baue_stadt_button)
    welt.camera.add_right(toolbar_buttons)

spieler_besitz = []