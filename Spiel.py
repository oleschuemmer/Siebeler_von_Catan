from Spielfeld import Spielfeld
from Ressource import Rohstoff

felder = []
plan = [
    ((2, 1), Rohstoff.Holz, 1),
    ((3, 1), Rohstoff.Holz, 1),
    ((4, 1), Rohstoff.Holz, 1),
    ((2, 2), Rohstoff.Holz, 1),
    ((3, 2), Rohstoff.Holz, 1),
    ((4, 2), Rohstoff.Holz, 1),
    ((5, 2), Rohstoff.Holz, 1),
    ((1, 3), Rohstoff.Holz, 1),
    ((2, 3), Rohstoff.Holz, 1),
    ((3, 3), Rohstoff.Holz, 1),
    ((4, 3), Rohstoff.Holz, 1),
    ((5, 3), Rohstoff.Holz, 1),
    ((2, 4), Rohstoff.Holz, 1),
    ((3, 4), Rohstoff.Holz, 1),
    ((4, 4), Rohstoff.Holz, 1),
    ((5, 4), Rohstoff.Holz, 1),
    ((2, 5), Rohstoff.Holz, 1),
    ((3, 5), Rohstoff.Holz, 1),
    ((4, 5), Rohstoff.Holz, 1)
]

for position, rohstoff_art, nummer in plan:
    felder.append(Spielfeld(position, rohstoff_art, nummer))



    def get_gebaeude(self, spielfeld): # hä?
        pass
        for gebaeude in self.platzierte_gebaeude:
            gebaeude.generiere_ertrag(spielfeld)


    def generiere_ertrag(self, wuerfel_zahl):
        pass
        for zeile in felder:
            for feld in zeile:
                feld.generiere_ertrag(wuerfel_zahl)

