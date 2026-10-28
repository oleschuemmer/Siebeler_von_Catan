from Spielfeld import Spielfeld

felder = []
plan = [
      (2, 1), (3, 1), (4, 1),
    (2, 2), (3, 2), (4, 2), (5, 2),
    (1, 3), (2, 3), (3, 3), (4, 3), (5, 3),
    (2, 4), (3, 4), (4, 4), (5, 4),
    (2, 5), (3, 5), (4, 5)
    ]
for position in plan:
    felder.append(Spielfeld(position))




    platzierte_gebaeude = [] # Alle Gebäude,die auf demSpielfeld platziert wurden

    def __init__(self, spieler):
        self.felder = []
        # Erstelle Felder und Wasserküsten

    def get_gebaeude(self, spielfeld):
        for gebaeude in self.platzierte_gebaeude:
            gebaeude.generiere_ertrag(spielfeld)


    def generiere_ertrag(self, wuerfel_zahl):
        for zeile in felder:
            for feld in zeile:
                feld.generiere_ertrag(wuerfel_zahl)

