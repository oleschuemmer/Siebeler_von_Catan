from Ressource import Resource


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
