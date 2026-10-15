from enum import Enum

class Ressource:

    class Rohstoff(Enum):
        HOLZ = "holz"
        LEHM = "lehm"
        ERZ  = "erz"
        WOLLE = "wolle"
        WEIZEN = "weizen"
        SAND = "sand"
        GOLD = "gold"
        WASSER = "wasser"

    class Handelsware(Enum):
        TUCH = "tuch"
        GELD ="geld"
        BUCH ="buch"


    WIEDERHOLTER_ROHSTOFF = (
        [Rohstoff.HOLZ, Rohstoff.BUCH],
        [Rohstoff.LEHM, Rohstoff.LEHM],
        [Rohstoff.ERZ, Rohstoff.GELD],
        [Rohstoff.WOLLE, Rohstoff.TUCH],
        [Rohstoff.WEIZEN, Rohstoff.WEIZEN]
    )

    def __init__(self, rohstoff_art, wiederholt=False):
        if wiederholt:
            self.rohstoff_art = WIEDERHOLTER_ROHSTOFF(rohstoff_art)
        else:
            self.rohstoff_art = rohstoff_art
