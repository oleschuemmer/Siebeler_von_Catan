from Spielfeld import Spielfeld
from Ressource import Rohstoff


felder = []
plan = [
    ((2, 1), Rohstoff.Holz, 1),
    ((3, 1), Rohstoff.Lehm, 2),
    ((4, 1), Rohstoff.Weizen, 3),
    ((2, 2), Rohstoff.Wolle, 4),
    ((3, 2), Rohstoff.Erz, 5),
    ((4, 2), Rohstoff.Holz, 6),
    ((5, 2), Rohstoff.Wolle, 1),
    ((1, 3), Rohstoff.Erz, 2),
    ((2, 3), Rohstoff.Lehm, 3),
    ((3, 3), Rohstoff.Weizen, 4),
    ((4, 3), Rohstoff.Lehm, 5),
    ((5, 3), Rohstoff.Holz, 6),
    ((2, 4), Rohstoff.Erz, 1),
    ((3, 4), Rohstoff.Wueste, 2),
    ((4, 4), Rohstoff.Wolle, 3),
    ((5, 4), Rohstoff.Holz, 4),
    ((2, 5), Rohstoff.Lehm, 5),
    ((3, 5), Rohstoff.Erz, 6),
    ((4, 5), Rohstoff.Wolle, 1)
]

for position, rohstoff_art, nummer in plan:
    felder.append(Spielfeld(position, rohstoff_art, nummer))

class Kosten:
    siedlung = [Rohstoff.Holz, Rohstoff.Lehm, Rohstoff.Wolle, Rohstoff.Weizen]
    strasse = [Rohstoff.Holz, Rohstoff.Lehm]
    stadt = [Rohstoff.Erz, Rohstoff.Erz, Rohstoff.Weizen, Rohstoff.Weizen, Rohstoff.Weizen]




    def get_gebaeude(self, spielfeld): # hä?
        pass
        for gebaeude in self.platzierte_gebaeude:
            gebaeude.generiere_ertrag(spielfeld)


    def generiere_ertrag(self, wuerfel_zahl):
        pass
        for zeile in felder:
            for feld in zeile:
                feld.generiere_ertrag(wuerfel_zahl)

