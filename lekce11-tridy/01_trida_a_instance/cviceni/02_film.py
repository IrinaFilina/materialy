# Cvičení 2 – Třída a instance
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Film. Konstruktor dostane název, rok a hodnocení
#    v procentech a uloží je do atributů.
#
#    Pak vytvoř dva filmy a vypiš, který má lepší hodnocení a kolik let
#    je mezi nimi:
#
#      Lepší hodnocení má Pelíšky (90 %).
#      Mezi filmy je 8 let.
#
#    Pelíšky jsou z roku 1999 s hodnocením 90 %, Vratné lahve z roku
#    2007 s hodnocením 79 %.

class Film:
    def __init__(self, nazev, rok, hodnoceni):
        self.nazev = nazev
        self.rok = rok
        self.hodnoceni = hodnoceni

pelisky = Film("Pelíšky", 1999, 90)
vratne_lahve = Film("Vratné lahve", 2007, 79)
lety = abs(pelisky.rok - vratne_lahve.rok)

if pelisky.hodnoceni > vratne_lahve.hodnoceni:
    print (f"{pelisky.nazev} ma vetsi hodnoceni nez {vratne_lahve.nazev}, mezi filmy je {lety} let")
else:
    print (f"{vratne_lahve.nazev} ma vetsi hodnoceni nez {pelisky.nazev}, mezi filmy je {lety} let")