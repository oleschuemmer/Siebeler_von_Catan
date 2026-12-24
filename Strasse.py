import miniworlds

class Strasse(miniworlds.Actor):
    def __init__(self, hex_position, besitzer):
        super().__init__(hex_position.position)
        self.besitzer = besitzer

    def on_setup(self):
        self.add_costume(f"Bilder/strasse_{self.besitzer.farbe}.png")
        self.size = (0.5, 0.5)