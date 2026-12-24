import Ressource
import miniworlds

class Gebaeude(miniworlds.Actor):
    def __init__(self, position, besitzer):
        super().__init__(position.position)
        self.besitzer = besitzer
        self.felder = []

    def on_setup(self):
        self.size = (0.5, 0.4)


    def generierter_betrag(self, welt):
        pass
        nachbarn = welt.get_tiles_in_ring(self.position_xy, 0)
        print(nachbarn)
        

class Siedlung(Gebaeude):
    def on_setup(self):
        super().on_setup()
        self.add_costume(f"Bilder/siedlung_{self.besitzer.farbe}.png")

    def siegpunkte(self):
        return 1


class Stadt(Gebaeude):
    def __init__(self, position, besitzer):
        super().__init__(position, besitzer)
        self.metropole = False

    def on_setup(self):
        super().on_setup()
        self.add_costume(f"Bilder/stadt_{self.besitzer.farbe}.png")


    def siegpunkte(self):
        if self.metropole:
            return 4
        else:
            return 2

