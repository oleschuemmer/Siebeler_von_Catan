from Ressource import Rohstoff
from Strasse import Strasse
import miniworlds
from Gebaeude import Siedlung, Stadt
from Spiel import Kosten
from collections import Counter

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

    def remove_ressource(self, ressourcen: list, anzahl = None):
        if anzahl == None:
            anzahl = 1
        for _ in range(anzahl):
            if type(ressourcen) == list:
                for ressource in ressourcen:
                   if ressource in self.ressourcen:
                       self.ressourcen.remove(ressource)
                   else:
                       raise ValueError("Ressource nicht vorhanden.")
            else:
                if ressourcen in self.ressourcen:
                    self.ressourcen.remove(ressourcen)
                else:
                    raise ValueError("Ressource nicht vorhanden.")



    def baue_strasse(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Counter(self.ressourcen) >= Counter(Kosten.strasse):
                        hex_position = welt.get_edge_from_pixel(mouse_position)
                        strasse = Strasse(hex_position, self)
                        if strasse.position in (alle_strassen.position for alle_strassen in self.strassen):
                            print("Es gibt bereits eine Straße an dieser Kante.")
                        else:
                             self.strassen.append(strasse)
                             self.remove_ressource(Kosten.strasse)
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Straße zu bauen.")

    def baue_siedlung(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Counter(self.ressourcen) >= Counter(Kosten.siedlung):
                        hex_position = welt.get_corner_from_pixel(mouse_position)
                        siedlung = Siedlung(hex_position, self, welt)
                        #if siedlung.nachbar_kanten == any(strasse.position for strasse in self.strassen):
                         #   print("Es gibt eine Straße an dieser Ecke.")
                        if siedlung.position in (alle_siedlungen.position for alle_siedlungen in self.gebaeude):
                            print("Es gibt bereits ein Gebäude an dieser Ecke.")
                        else:
                            self.gebaeude.append(siedlung)
                            siedlung.nachbarn_anzeigen()
                            self.remove_ressource(Kosten.siedlung)
                        #self.darf_bauen = False
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Siedlung zu bauen.")


    def baue_stadt(self, welt):
            self.darf_bauen = True
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                if self.darf_bauen:
                    if Counter(self.ressourcen) >= Counter(Kosten.stadt):
                        hex_position = welt.get_corner_from_pixel(mouse_position)
                        stadt = Stadt(hex_position, self, welt)
                        if stadt.position in (alle_staedte.position for alle_staedte in self.gebaeude):
                            print("Es gibt bereits ein Gebäude an dieser Ecke.")
                        else:
                            self.gebaeude.append(stadt)
                            self.remove_ressource(Kosten.stadt)
                    else:
                        self.darf_bauen = False
                        print("Nicht genügend Ressourcen, um eine Stadt zu bauen.")
