import miniworlds

class Strasse(miniworlds.Rectangle):
    def __init__(self, kante, besitzer):
        super().__init__(kante.position, 0.2, 0.2)
        self.besitzer = besitzer
    def on_setup(self):
        self.color = (139, 69, 19)
