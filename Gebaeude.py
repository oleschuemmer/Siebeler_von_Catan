import Ressource
import miniworlds

class Gebaeude(miniworlds.Actor):
    # TODO: Definiere das Atrtrivut Felder als Array von maximal drei angrenzenden Feldern, wuf die das Gebäude gebaut sein kann
    def __init__(self, position, besitzer):
        super().__init__(position.position)
        self.besitzer = besitzer
        self.felder = []

    def on_setup(self):
        self.color = (0, 100, 255)

    def generierter_betrag(self):
        pass
        

class Siedlung(Gebaeude):

    def siegpunkte(self):
        return 1


class Stadt(Gebaeude):
    def __init__(self, position, besitzer):
        super().__init__(position, besitzer)
        self.metropole = False


    def siegpunkte(self):
        if self.metropole:
            return 4
        else:
            return 2


