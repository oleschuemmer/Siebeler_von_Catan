import miniworlds
from Ressource import Rohstoff


welt = miniworlds.HexWorld(7, 7, tile_size= 65)
welt.background.grid = False
welt.add_background("Bilder/Hintergrund.jpg")

from Spiel import felder, alle_spieler, darf_bauen_strasse, buttons, toolbar, toolbar_sichtbar
import Spieler
from Funktionen import begruessung, button_register
from Spieler import baue_strasse_register, baue_stadt_register, baue_siedlung_register
toolbar_sichtbar(welt)
begruessung(welt)


button_register(welt)
baue_siedlung_register(welt)
baue_stadt_register(welt)
baue_strasse_register(welt)
welt.run()
