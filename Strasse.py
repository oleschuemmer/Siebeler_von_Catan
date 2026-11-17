import miniworlds

class Strasse(miniworlds.Actor):
    def __init__(self, kante, besitzer):
        super().__init__(kante.position)
        self.besitzer = besitzer
        self.kante = kante
        
    def on_setup(self):
        self.add_costume("Bilder/Strasse.png")
        self.size = (0.5, 0.5)