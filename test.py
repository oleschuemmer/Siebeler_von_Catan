import miniworlds
from Ressource import Rohstoff
import Gebaeude

welt = miniworlds.HexWorld(60,60)

class Spielfeld(miniworlds.Actor):

    def __init__(self, position : tuple, rohstoff_art, nummer):
        super().__init__(position)
        self.rohstoff_art = rohstoff_art
        self.nummer = nummer

    def on_setup(self):
        if self.rohstoff_art == Rohstoff.Holz:
            self.add_costume("Bilder/Feld_Holz.png")
        elif self.rohstoff_art == Rohstoff.Lehm:
            self.add_costume("Bilder/Feld_Lehm.png")
        elif self.rohstoff_art == Rohstoff.Erz:
            self.add_costume("Bilder/Feld_Erz.png")
        elif self.rohstoff_art == Rohstoff.Wolle:
            self.add_costume("Bilder/Feld_Wolle.png")
        elif self.rohstoff_art == Rohstoff.Weizen:
            self.add_costume("Bilder/Feld_Weizen.png")
        elif self.rohstoff_art == Rohstoff.Wueste:
            self.add_costume("Bilder/Feld_Wueste.png")

felder = []
plan = [
    ((2, 1), Rohstoff.Holz, 1),
    ((3, 1), Rohstoff.Holz, 1),
    ((4, 1), Rohstoff.Holz, 1),
    ((2, 2), Rohstoff.Holz, 1),
    ((3, 2), Rohstoff.Holz, 1),
    ((4, 2), Rohstoff.Holz, 1),
    ((5, 2), Rohstoff.Holz, 1),
    ((1, 3), Rohstoff.Holz, 1),
    ((2, 3), Rohstoff.Holz, 1),
    ((3, 3), Rohstoff.Holz, 1),
    ((4, 3), Rohstoff.Holz, 1),
    ((5, 3), Rohstoff.Holz, 1),
    ((2, 4), Rohstoff.Holz, 1),
    ((3, 4), Rohstoff.Holz, 1),
    ((4, 4), Rohstoff.Holz, 1),
    ((5, 4), Rohstoff.Holz, 1),
    ((2, 5), Rohstoff.Holz, 1),
    ((3, 5), Rohstoff.Holz, 1),
    ((4, 5), Rohstoff.Holz, 1)
]

for position, rohstoff_art, nummer in plan:
    felder.append(Spielfeld(position, rohstoff_art, nummer))

siedlung = Gebauede()

welt.run()