# Cvičení 2 – Dědičnost
# Než soubor spustíš, zkus uhodnout, co vypíše.

# Projdi program níž a ke každému řádku s otazníkem napiš do komentáře,
# co vypíše. Když si myslíš, že spadne, napiš, jakou chybou.
#
# Pak soubor spusť (Run) a porovnej. Řádek 8 je zakomentovaný, protože
# by program zastavil. Odkomentuj ho až nakonec.

class Vozidlo:
    def __init__(self, nazev):
        self.nazev = nazev
        self.najeto = 0

    def jed(self, km):
        self.najeto += km
        print(f"{self.nazev}: celkem {self.najeto} km")


class Auto(Vozidlo):
    def zatrub(self):
        print(f"{self.nazev}: Tú tú!")


class Kolo(Vozidlo):
    def zazvon(self):
        print(f"{self.nazev}: Crrr!")


fabia = Auto("Fabia")
favorit = Kolo("Favorit")

fabia.jed(100)                          # 1 Fabia: celkem 100 km
favorit.jed(20)                         # 2 Favorit: celkem 20 km
fabia.jed(50)                           # 3 Fabia: celkem 150 km
fabia.zatrub()                          # 4 Fabia: Tú tú!
favorit.zazvon()                        # 5 Favorit: Crrr!"
print(isinstance(favorit, Vozidlo))     # 6 True
print(isinstance(favorit, Auto))        # 7 False
favorit.zatrub()                        # 8 spadne, 'Kolo' object has no attribute 'zatrub'
