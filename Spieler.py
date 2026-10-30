from Ressource import Rohstoff
from Strasse import Strasse
import miniworlds
from Gebaeude import Siedlung, Stadt

class Spieler:
    def __init__(self, name: str):
        self.name = name
        self.siegpunkte = 0
        self.ressourcen = []
        self.gebaeude = []
        self.strassen = []

    def add_ressource(self, ressource: Rohstoff, anzahl: int ):
        for _ in range(anzahl):
            self.ressourcen.append(ressource)

    def remove_ressource(self, ressource: Rohstoff, anzahl: int):
        for _ in range(anzahl):
            if ressource in self.ressourcen:
                self.ressourcen.remove(ressource)


    def baue_strasse(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Rohstoff.Holz in self.ressourcen:
                        kante = welt.get_edge_from_pixel(mouse_position)
                        strasse = Strasse(kante, self)
                        self.strassen.append(strasse)
                        self.remove_ressource(Rohstoff.Holz, 1)
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Straße zu bauen.")

    def baue_siedlung(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Rohstoff.Holz in self.ressourcen:
                        ecke = welt.get_corner_from_pixel(mouse_position)
                        siedlung = Siedlung(ecke, self)
                        self.gebaeude.append(siedlung)
                        self.remove_ressource(Rohstoff.Holz, 1)
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Siedlung zu bauen.")


    def baue_stadt(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Rohstoff.Holz in self.ressourcen:
                        ecke = welt.get_corner_from_pixel(mouse_position)
                        stadt = Stadt(ecke, self)
                        self.gebaeude.append(stadt)
                        self.remove_ressource(Rohstoff.Holz, 1)
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Stadt zu bauen.")
