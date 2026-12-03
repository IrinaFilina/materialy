# Cvičení 1 – Třída a instance
# Nejdřív odhadni, potom soubor spusť (Run).

# Ke každému řádku dopiš do komentáře, jakou třídu podle tebe vypíše.
#    Pak soubor spusť a porovnej. Kde ses spletla, zjisti proč.
#    Některé názvy tříd jsi ještě neviděla. Zkus je odhadnout podle
#    toho, jakou hodnotu výraz vrátí.


class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek


anna = Ucet("Anna", 1000)

print(type("5"))                    # str
print(type(5 / 2))                  # float
print(type(("Anna", 34)))           # tuple
print(type("Anna Nová".split()))    # list
print(type("42".isdigit()))         # boolin
print(type(None))                   # none
print(type(anna))                   # trida
print(type(anna.majitel))           # instance str
print(type(anna.zustatek))          # instance int
