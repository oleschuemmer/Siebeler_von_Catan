class Spiel:
    felder[][] = []
    platzierte_gebaeude = [] # Alle Gebäude,die auf demSpielfeld platziert wurden

    def __init__(self, groesse, spieler):
        self.felder = [ [ ] ]
        # Erstelle Felder und Wasserküsten

    def get_gebaeude(self, spielfeld):
        for gebaeude in self.platzierte_gebaeude:
            gebaeude.generiere_ertrag(spielfeld)


    def generiere_ertrag(self, wuerfel_zahl):
        for zeile in felder:
            for feld in zeile:
                feld.generiere_ertrag(wuerfel_zahl)

