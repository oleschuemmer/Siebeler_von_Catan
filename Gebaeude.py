import Ressource
import miniworlds

class Gebaeude(miniworlds.Actor):
    def __init__(self, position, besitzer, welt):
        super().__init__(position.position)
        self.besitzer = besitzer
        self.nachbar_felder = position.get_neighbour_tiles().position
        self.nachbar_kanten = position.get_neighbour_edges().position
        self.nachbar_ecken = position.get_neighbour_corners().position
        self.felder = []

    def on_setup(self):
        self.size = (0.5, 0.4)

    def nachbarn_anzeigen(self):
        pass #zeigt die Nachbarn der Siedlung an, als position
        #print("Nachbarn:", [felder.position for felder in self.nachbar_felder])
        #print("Nachbar Kanten:", [kanten.position for kanten in self.nachbar_kanten])
        #print("Nachbar Ecken:", [ecken.position for ecken in self.nachbar_ecken])

    def generierter_betrag(self, welt):
        pass
        nachbarn = welt.get_tiles_in_ring(self.position_xy, 0)
        print(nachbarn)
        

class Siedlung(Gebaeude):
    def on_setup(self):
        super().on_setup()
        self.add_costume("Bilder/Siedlung.jpg")

    def siegpunkte(self):
        return 1


class Stadt(Gebaeude):
    def __init__(self, position, besitzer, welt):
        super().__init__(position, besitzer, welt)
        self.metropole = False

    def on_setup(self):
        super().on_setup()
        self.add_costume("Bilder/Stadt.png")


    def siegpunkte(self):
        if self.metropole:
            return 4
        else:
            return 2

