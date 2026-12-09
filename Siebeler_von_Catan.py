import miniworlds
from Ressource import Rohstoff


welt = miniworlds.HexWorld(7, 7, tile_size= 65)
welt.background.grid = False
welt.add_background("Bilder/Hintergrund.jpg")

from Spiel import felder
import Spieler
from Funktionen import begruessung

begruessung(welt)



welt.run()





spieler1 = Spieler.Spieler(input("Name Spieler 1: "))

spieler1.add_ressource(Rohstoff.Holz, 10)
spieler1.add_ressource(Rohstoff.Lehm, 10)
spieler1.add_ressource(Rohstoff.Wolle, 10)
spieler1.add_ressource(Rohstoff.Weizen, 6)
spieler1.add_ressource(Rohstoff.Erz, 4)

spieler1.baue_strasse(welt)
spieler1.baue_siedlung(welt)
spieler1.baue_stadt(welt)