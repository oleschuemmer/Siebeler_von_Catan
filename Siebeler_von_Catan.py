import miniworlds

class Spieler:
    def __init__(self, name: str):
        self.name = name
        self.siegpunkte = 0

        self.resourcen = []
        self.gebaeude = []
        self.strassen = []

    def add_resource(self, resource: Resource):
        self.resourcen.append(resource)

    def remove_resource(self, resource: Resource):
        if resource in self.resourcen:
            self.resourcen.remove(resource)

    def baue_strasse(self, strasse):
        self.strassen.append(strasse)
        strasse.besitzer = self

    def baue_siedlung(self, siedlung):
        self.gebaeude.append(siedlung)
        siedlung.besitzer = self

    def baue_stadt(self, stadt):
        self.gebaeude.append(stadt)
        stadt.besitzer = self



class Resource:
    def __init__(self, typ: str, menge: int):
        self.menge = menge
        self.typ = typ

class Gebaeude:
    def __init__(self, position: tuple, besitzer = None, siegpunkte: int):
        self.position = position
        self.besitzer = besitzer
        self.siegpunkte = siegpunkte

class Siedlung(Gebaeude):
    def __init__(self, position: tuple, besitzer = None):
        super().__init__(position, besitzer)
        siegpunkte = 1

class Stadt(Gebaeude):
    def __init__(self, position: tuple, besitzer = None):
        super().__init__(position, besitzer)
        siegpunkte = 2

class Strasse:
    def __init__(self, position: tuple, besitzer = None):
        self.position = position
        self.besitzer = besitzer

spieler = Spieler("Ole")
