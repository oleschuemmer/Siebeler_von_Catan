import miniworlds
from Spiel import alle_spieler, buttons, spieler_am_zug, darf_bauen_strasse, darf_bauen_siedlung, darf_bauen_stadt
from Ressource import Rohstoff
from Gebaeude import Siedlung

def nachbar_ecken(position):
    return [corner.position for corner in position.get_neighbour_corners()]

def nachbar_kanten(position):
    return [edge.position for edge in position.get_neighbour_edges()]


    

def namen_abfrage(spieler_anzahl, welt):
    global i
    i = 0
    def spieler_erstellen(name):
        import Spieler
        global spieler_am_zug
        spieler = Spieler.Spieler(name)
        alle_spieler.append(spieler)
        if i < spieler_anzahl:
            namen_abfrage_dialogbox(spieler_anzahl, welt)
        else: 
            toolbar_erstellen()
            anfangsressourcen()
            set_spieler_am_zug(spieler)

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


spieler_namen_boxen = []
def toolbar_erstellen():
    positionen = [(2, 0), (3, 0), (4, 0), (5, 0)]
    farben = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]
    miniworlds.Text((1,0), "Spieler:")
    for i in range(len(alle_spieler)):
        spieler_name_box = miniworlds.Rectangle(positionen[i], 1, 0.5)
        spieler_name_box.add_costume("Bilder/namensschild.png")
        spieler_name_box.border = 0
        spieler_name_box.border_color = (255, 0, 0)
        spieler_namen_boxen.append(spieler_name_box)
        spieler_name = miniworlds.Text(positionen[i], alle_spieler[i].name)
        spieler_name.font_size = 5
        spieler_name.color = (0, 0, 0)
        

        
def naechste_runde():
    if len(alle_spieler) == 0:
        return
    for i in range (len(alle_spieler) - 1):
        if get_spieler_am_zug() == alle_spieler[i]:
            set_spieler_am_zug(alle_spieler[i+1])
            return
    if get_spieler_am_zug() == alle_spieler[len(alle_spieler) - 1]:
        set_spieler_am_zug(alle_spieler[0])

    


def anfangsressourcen():
    for i in range(len(alle_spieler)):
        alle_spieler[i].add_ressource(Rohstoff.Holz, 10)
        alle_spieler[i].add_ressource(Rohstoff.Lehm, 10)
        alle_spieler[i].add_ressource(Rohstoff.Wolle, 10)
        alle_spieler[i].add_ressource(Rohstoff.Weizen, 6)
        alle_spieler[i].add_ressource(Rohstoff.Erz, 4)


def get_spieler_am_zug():
    global spieler_am_zug
    if spieler_am_zug == None:
        spieler_am_zug = alle_spieler[0]
    return spieler_am_zug

def set_spieler_am_zug(spieler):
    global spieler_am_zug
    if spieler != None:
        spieler_am_zug = spieler

def get_darf_bauen_strasse():
    global darf_bauen_strasse
    if darf_bauen_strasse != None:
        return darf_bauen_strasse

def set_darf_bauen_strasse(false_oder_true):
    global darf_bauen_strasse
    if false_oder_true != None:
        darf_bauen_strasse = false_oder_true

def get_darf_bauen_stadt():
    global darf_bauen_stadt
    if darf_bauen_stadt != None:
        return darf_bauen_stadt

def set_darf_bauen_stadt(false_oder_true):
    global darf_bauen_stadt
    if false_oder_true != None:
        darf_bauen_stadt = false_oder_true

def get_darf_bauen_siedlung():
    global darf_bauen_siedlung
    if darf_bauen_siedlung != None:
        return darf_bauen_siedlung

def set_darf_bauen_siedlung(false_oder_true):
    global darf_bauen_siedlung
    if false_oder_true != None:
        darf_bauen_siedlung = false_oder_true



def button_register(welt):
    @welt.register
    def on_message(self, message):
        if message == "Nächste Runde":
            naechste_runde()
        if message == "Baue eine Siedlung":
            get_spieler_am_zug().baue_siedlung()
        if message == "Baue eine Strasse":
            get_spieler_am_zug().baue_strasse()
        if message == "Baue eine Stadt":
            get_spieler_am_zug().baue_stadt()


    



def würfelwurf():
    import random
    return random.randint(1, 6) + random.randint(1, 6)




