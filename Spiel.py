from Spielfeld import Spielfeld
from Ressource import Rohstoff
import miniworlds


nummern = []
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
    #nummern.append(miniworlds.TextBox(position, 60, 60, text=nummer))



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

naechste_runde_button = miniworlds.Button(" ")
naechste_runde_button.add_costume("Bilder/button_naechste_runde.png")
buttons.append(naechste_runde_button)
baue_siedlung_button = miniworlds.Button("  ")
baue_siedlung_button.add_costume("Bilder/siedlung_weiss.png")
buttons.append(baue_siedlung_button)
def baue_siedlung_button_blinken(x):
    if x:
        baue_siedlung_button.costume.add_image("Bilder/siedlung_rot.png")
        baue_siedlung_button.costume.animate(loop=True)
        baue_siedlung_button_blinkt = True
    else:
        baue_siedlung_button.costume.animate(loop=False)
        baue_siedlung_button.add_costume("Bilder/siedlung_weiss.png")
        baue_siedlung_button_blinkt = False
def baue_siedlung_button_blinkt():
    return baue_siedlung_button_blinkt
baue_strasse_button = miniworlds.Button("   ")
buttons.append(baue_strasse_button)
baue_strasse_button.add_costume("Bilder/strasse_weiss.png")
baue_stadt_button = miniworlds.Button("    ")
buttons.append(baue_stadt_button)
baue_stadt_button.add_costume("Bilder/stadt_weiss.png")

#ganz komischer workaround mit den leerzeichen, vllt. noch anpassen!

toolbar = miniworlds.Toolbar()
toolbar.padding_right = 0
toolbar.padding_left = 0
toolbar.padding_top = 100
toolbar.add_background("Bilder/Menue")
toolbar.add(naechste_runde_button)
toolbar.add(baue_siedlung_button)
toolbar.add(baue_strasse_button)
toolbar.add(baue_stadt_button)

def toolbar_sichtbar(welt):
    welt.camera.add_right(toolbar)

def toolbar_hinzufügen(widget):
    toolbar.add(widget)


spieler_besitz = []