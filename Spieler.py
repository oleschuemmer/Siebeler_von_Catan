from Ressource import Ressource
from Strasse import Strasse
import miniworlds
from Gebaeude import Siedlung, Stadt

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
        

    def baue_siedlung(self, welt):
        @welt.register
        def on_mouse_left(a, mouse_position):
            ecke = welt.get_corner_from_pixel(mouse_position)
            siedlung = Siedlung(ecke, self)
            self.gebaeude.append(siedlung)


    def baue_stadt(self, welt):
            @welt.register
            def on_mouse_left(a, mouse_position):
                 ecke = welt.get_corner_from_pixel(mouse_position)
                 stadt = Stadt(ecke, self)
                 self.gebaeude.append(stadt)
