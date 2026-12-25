from Spielfeld import Spielfeld
from Ressource import Rohstoff
import miniworlds
import random


nummern = []
felder = []
positionen = [(2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (4, 2), (5, 2),
              (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (2, 4), (3, 4), (4, 4), (5, 4),
              (2, 5), (3, 5), (4, 5)]

rohstoffe = [Rohstoff.Holz, Rohstoff.Lehm, Rohstoff.Weizen,
             Rohstoff.Erz, Rohstoff.Wolle, Rohstoff.Wueste]

plan = []

for position in positionen: 
    plan.append((position, rohstoffe[random.randint(0, 5)], random.randint(1, 6)))



for position, rohstoff_art, nummer in plan:
    felder.append(Spielfeld(position, rohstoff_art, nummer))
    zahl = miniworlds.Actor(position)
    zahl.add_costume(f"Bilder/{nummer}")
    nummern.append(zahl)



class Kosten:
    siedlung = [Rohstoff.Holz, Rohstoff.Lehm, Rohstoff.Wolle, Rohstoff.Weizen]
    strasse = [Rohstoff.Holz, Rohstoff.Lehm]
    stadt = [Rohstoff.Erz, Rohstoff.Erz, Rohstoff.Weizen, Rohstoff.Weizen, Rohstoff.Weizen]


alle_spieler = []

darf_bauen_strasse = False
darf_bauen_stadt = False
darf_bauen_siedlung = False

spieler_am_zug = None
wuerfel_ergebnis = None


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


wuerfel_button = miniworlds.Button("     ")
animations_costume = wuerfel_button.add_costume("Bilder/wuerfel_3.png")
wuerfel_button.costume.add_images(["Bilder/wuerfel_2.png",
                             "Bilder/wuerfel_4.png", "Bilder/wuerfel_3.png",
                             "Bilder/wuerfel_5.png", 
                             "Bilder/wuerfel_6.png", "Bilder/wuerfel_1.png"])
wuerfel_button.add_costumes(["Bilder/wuerfel_1.png", "Bilder/wuerfel_2.png",
                             "Bilder/wuerfel_3.png",
                             "Bilder/wuerfel_4.png", "Bilder/wuerfel_5.png", 
                             "Bilder/wuerfel_6.png"])
wuerfel_button.padding_top = 80
wuerfel_button.padding_bottom = 120
buttons.append(wuerfel_button)

def wurf_beenden():
    animations_costume.animate(loop=False)
    import random
    wuerfel_index = random.randint(2, 7)
    wuerfel_button.switch_costume(wuerfel_index)
    from Funktionen import set_wuerfel_ergebnis
    set_wuerfel_ergebnis(wuerfel_index - 1)


def wuerfelwurf():
    wuerfel_button.switch_costume(animations_costume)
    animations_costume.animate(10)
    miniworlds.ActionTimer(150, wurf_beenden)


#ganz komischer workaround mit den leerzeichen, vllt. noch anpassen!

toolbar = miniworlds.Toolbar()
toolbar.padding_right = 0
toolbar.padding_left = 0
toolbar.padding_top = 150
toolbar.add_background("Bilder/Menue")
toolbar.add(naechste_runde_button)
toolbar.add(baue_siedlung_button)
toolbar.add(baue_strasse_button)
toolbar.add(baue_stadt_button)
toolbar.add(wuerfel_button)

def toolbar_sichtbar(welt):
    welt.camera.add_right(toolbar)

def toolbar_hinzufügen(widget):
    toolbar.add(widget)


spieler_besitz = []