import miniworlds

class Spielfeld(miniworlds.Actor):
    def on_setup(self):
        self.color = (255, 0, 0)

    #def __init__(self, spiel, rohstoff_art, nummer):
        #self.spiel = spiel
        #self.rohstoff_art = rohstoff_art
        #self.nummer = nummer
        #self.besetzt = False

    def generiere_ertrag (self, wuerfelzahl):
        if (wuerfelzahl == self.nummer):
            if not self.besetzt :
                for gebaeude in self.spiel.get_gebaeude(self):
                    gebaeude.generiere_ertrag(self.rohstoff_art)




