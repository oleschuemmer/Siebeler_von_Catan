import miniworlds
from Ressource import Rohstoff

welt = miniworlds.HexWorld(7, 7, tile_size= 65)
welt.background.grid = True
#welt.add_background("Bilder/Hintergrund.jpg")

from Spiel import felder
import Spieler


spieler1 = Spieler.Spieler(input("Name Spieler 1: "))

spieler1.add_ressource(Rohstoff.Holz, 20)

#spieler1.baue_strasse(welt)
spieler1.baue_siedlung(welt)
#spieler1.baue_stadt(welt)

#if spieler1.gebaeude[0].generierter_betrag(welt) is not None: # hier funktioniert nix
 #   print(spieler1.gebaeude[0].generierter_betrag(welt))

welt.run()
