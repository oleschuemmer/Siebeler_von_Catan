from Ressource import Rohstoff
from Strasse import Strasse
import miniworlds
from Gebaeude import Siedlung, Stadt
from Spiel import Kosten
from Funktionen import nachbar_ecken, nachbar_kanten 
from Funktionen import get_spieler_am_zug
from Funktionen import get_darf_bauen_strasse, set_darf_bauen_strasse
from Funktionen import get_darf_bauen_stadt, set_darf_bauen_stadt
from Funktionen import get_darf_bauen_siedlung, set_darf_bauen_siedlung
from collections import Counter
from Spiel import alle_spieler



class Spieler:
    def __init__(self, name: str):
        self.name = name
        self.siegpunkte = 0
        self.ressourcen = []
        self.gebaeude = []
        self.strassen = []
        self.erste_runde = True
        self.name_label = None
        self.farbe = None

    def add_ressource(self, ressource: Rohstoff, anzahl: int):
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

    def baue_strasse(self):
        set_darf_bauen_strasse(True)

    def baue_stadt(self):
        set_darf_bauen_stadt(True)

    def baue_siedlung(self):
        set_darf_bauen_siedlung(True)

    def get_erste_runde(self):
        return self.erste_runde
    def set_erste_runde_vorbei(self):
        self.erste_runde = False



    


def baue_siedlung_register(welt):
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                darf_bauen_siedlung = get_darf_bauen_siedlung()
                spieler_am_zug = get_spieler_am_zug()
                if darf_bauen_siedlung:
                    erste_runde = spieler_am_zug.get_erste_runde()
                    if Counter(spieler_am_zug.ressourcen) >= Counter(Kosten.siedlung): 
                        hex_position = welt.get_corner_from_pixel(mouse_position)
                        if erste_runde or any(strasse.position in nachbar_kanten(hex_position) for strasse in spieler_am_zug.strassen):
                            siedlung = Siedlung(hex_position, spieler_am_zug)
                            if erste_runde:
                                spieler_am_zug.set_erste_runde_vorbei()
                            if siedlung.position in (alle_siedlungen.position for alle_siedlungen in spieler_am_zug.gebaeude):
                                welt.dialog.msgbox("Es gibt bereits ein Gebäude an dieser Ecke.")
                            else:
                                spieler_am_zug.gebaeude.append(siedlung)
                                spieler_am_zug.remove_ressource(Kosten.siedlung)
                                set_darf_bauen_siedlung(False)
                        else:
                            welt.dialog.msgbox("Es gibt keine Straße, die zu dieser Ecke führt. Du kannst hier keine Siedlung bauen.")
                            set_darf_bauen_siedlung(False)
                    else:
                        set_darf_bauen_siedlung(False)
                        welt.dialog.msgox("Nicht genügend Ressourcen, um eine Siedlung zu bauen.")

def baue_stadt_register(welt):
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                darf_bauen_stadt = get_darf_bauen_stadt()
                spieler_am_zug = get_spieler_am_zug()
                if darf_bauen_stadt:
                    if Counter(spieler_am_zug.ressourcen) >= Counter(Kosten.stadt):
                        hex_position = welt.get_corner_from_pixel(mouse_position)
                        if any(strasse.position in nachbar_kanten(hex_position) for strasse in spieler_am_zug.strassen):
                            stadt = Stadt(hex_position, spieler_am_zug)
                            if stadt.position in (alle_staedte.position for alle_staedte in spieler_am_zug.gebaeude):
                                welt.dialog.msgbox("Es gibt bereits ein Gebäude an dieser Ecke.")
                            else:
                                spieler_am_zug.gebaeude.append(stadt)
                                spieler_am_zug.remove_ressource(Kosten.stadt)
                                set_darf_bauen_stadt(False)
                        else:
                            welt.dialog.msgbox("Es gibt keine Straße, die zu dieser Ecke führt. Du kannst hier keine Stadt bauen.")
                            set_darf_bauen_stadt(False)
                    else:
                        set_darf_bauen_stadt(False)
                        welt.dialog.msgbox("Nicht genügend Ressourcen, um eine Stadt zu bauen.")
                        

def baue_strasse_register(welt):
            @welt.register
            def on_mouse_left_down(a, mouse_position):
                darf_bauen_strasse = get_darf_bauen_strasse()
                if darf_bauen_strasse:
                    spieler_am_zug = get_spieler_am_zug()
                    if Counter(spieler_am_zug.ressourcen) >= Counter(Kosten.strasse):
                        hex_position = welt.get_edge_from_pixel(mouse_position)
                        if any(gebaeude.position in nachbar_ecken(hex_position) for gebaeude in spieler_am_zug.gebaeude):
                            strasse = Strasse(hex_position, spieler_am_zug)
                            if strasse.position in (alle_strassen.position for alle_strassen in spieler_am_zug.strassen):
                                welt.dialog.msgbox("Es gibt bereits eine Straße an dieser Kante.")
                            else:
                                spieler_am_zug.strassen.append(strasse)
                                spieler_am_zug.remove_ressource(Kosten.strasse)
                                set_darf_bauen_strasse(False)
                        else:
                            welt.dialog.msgbox("Es gibt keine Siedlung oder Stadt, die zu dieser Kante führt. Du kannst hier keine Straße bauen.")
                            set_darf_bauen_strasse(False)
                    else:
                        set_darf_bauen_strasse(False)
                        welt.dialog.msgbox("Nicht genügend Ressourcen, um eine Straße zu bauen.")