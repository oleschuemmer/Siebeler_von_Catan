from Ressource import Ressource
from Strasse import Strasse
import miniworlds

class Spieler:
    def __init__(self, name: str):
        self.name = name
        self.siegpunkte = 0
        self.resourcen = []
        self.gebaeude = []
        self.strassen = []



    def add_resource(self, ressource: Ressource):
        self.resourcen.append(ressource)

    def remove_resource(self, ressource: Ressource):
        if ressource in self.ressourcen:
            self.ressourcen.remove(ressource)



    def baue_strasse(self, welt):
            @welt.register
            def on_mouse_left(a, mouse_position):
                 kante = welt.get_edge_from_pixel(mouse_position)
                 strasse = Strasse(kante, self)
                 self.strassen.append(strasse)
        

    def baue_siedlung(self, siedlung):
        self.gebaeude.append(siedlung)
        siedlung.besitzer = self

    def baue_stadt(self, stadt):
        self.gebaeude.append(stadt)
        stadt.besitzer = self
