import miniworlds
from Ressource import Rohstoff

welt = miniworlds.HexWorld(7, 7, tile_size=65)
welt.background.grid = False

from Spiel import felder
import Spieler


spieler1 = Spieler.Spieler(input("Name Spieler 1: "))

spieler1.add_ressource(Rohstoff.Holz, 10)

#spieler1.baue_strasse(welt)
#spieler1.baue_siedlung(welt)
#spieler1.baue_stadt(welt)

welt.run()