import Ressource

class Gebaeude:
    # TODO: Definiere das Atrtrivut Felder als Array von maximal drei angrenzenden Feldern, wuf die das Gebäude gebaut sein kann

    def __init__(self, besitzer = None):
        self.besitzer = besitzer
        self.felder = []

    def generiere_ertrag(self, feld, wiederholt=False):
        if self.felder.has(feld):
            self.besitzer.nimm_ressource (Ressource(rohstoff_art, wiederholt))

    def baue(self, angrenzede_felder):
        self.felder = angrenzede_felder

class Siedlung(Gebaeude):
    def __init__(self, besitzer = None):
        super().__init__(besitzer)

    def siegpunkte(self):
        return 1


class Stadt(Gebaeude):
    def __init__(self, besitzer = None):
        super().__init__(besitzer)
        self.metropole = False
        self.sabotiert = False


    def siegpunkte(self):
        if self.metropole:
            return 4
        else:
            return 2

    def generiere_ertrag(self, feld):
        super().generiere_ertrag(feld)
        if not self.sabotiert:  # Städte sind prouktiver und lassen einfach nochmal erwirtschaften
            super().generiere_ertrag(feld, true)

