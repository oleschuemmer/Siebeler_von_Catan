import miniworlds
from Ressource import Rohstoff

class Spielfeld(miniworlds.Actor):

    def __init__(self, position : tuple, rohstoff_art, nummer):
        super().__init__(position)
        self.rohstoff_art = rohstoff_art
        self.nummer = nummer

    def on_setup(self):
        if self.rohstoff_art == Rohstoff.Holz:
            self.color = (0, 100, 0)
        else:
            self.color = (255, 0, 0) # TODO: Füge weitere Farben für andere Rohstoffarten hinzu




