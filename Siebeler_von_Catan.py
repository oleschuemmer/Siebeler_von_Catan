import miniworlds

welt = miniworlds.HexWorld(7, 7, tile_size=50)
welt.background.grid = False

from Spiel import felder
import Spieler


spieler1 = Spieler.Spieler(input("Name Spieler 1: "))
#spieler1.baue_strasse(welt)
spieler1.baue_siedlung(welt)

welt.run()