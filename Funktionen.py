import miniworlds
import Spieler

def nachbar_ecken(position):
    return [corner.position for corner in position.get_neighbour_corners()]

def nachbar_kanten(position):
    return [edge.position for edge in position.get_neighbour_edges()]



    

def namen_abfrage(spieler_anzahl, welt):
    global i
    i = 0
    def spieler_erstellen(name):
        spieler = Spieler.Spieler(name)
        if i < spieler_anzahl:
            namen_abfrage_dialogbox(spieler_anzahl, welt)

    def namen_abfrage_dialogbox(spieler_anzahl, welt):
        global i
        welt.dialog.enterbox(
        f"Wie lautet der Name des {i + 1}. Spielers?", 
        "Willkommen", 
        callback=spieler_erstellen,
        )
        i += 1
    namen_abfrage_dialogbox(spieler_anzahl, welt)



def spieleranzahl_abfrage(welt):
    def auswahl_spieleranzahl(auswahl):
        if auswahl == "1 Spieler":
            spieler_anzahl = 1 
        elif auswahl == "2 Spieler":
            spieler_anzahl = 2
        elif auswahl == "3 Spieler":
            spieler_anzahl = 3
        elif auswahl == "4 Spieler":
            spieler_anzahl = 4
        namen_abfrage(spieler_anzahl, welt)
    welt.dialog.choicebox(
        "Mit wie vielen Spielern möchtest du spielen?",
        "Willkommen",
        choices = ["1 Spieler", "2 Spieler", "3 Spieler", "4 Spieler"],
        callback=auswahl_spieleranzahl
    )

def begruessung(welt):
    def button_geklickt(a):
        if a:
            spieleranzahl_abfrage(welt)
    welt.dialog.msgbox(
        "Dem Klassiker mit viel Spiel, Spaß und Siebel! \n"
        "Viel Spaß beim Spielen!",
        "Willkommen zu Siebeler von Catan",
        button="Starten",
        callback=button_geklickt
        )
    


def würfelwurf():
    import random
    return random.randint(1, 6) + random.randint(1, 6)