from Spiel import felder
import miniworlds

welt = miniworlds.HexWorld(7, 7, tile_size=50)
welt.background.grid = True


welt.run()