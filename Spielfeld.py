import miniworlds
from Ressource import Rohstoff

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
        self.size = (1.15, 1.15)



