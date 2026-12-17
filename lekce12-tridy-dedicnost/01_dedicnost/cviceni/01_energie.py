# Cvičení 1 – Dědičnost
# Doplň kód pod zadání a soubor spusť (Run).

# Každá osoba má jméno a energii. Může se unavit i posílit (nejvýš na
# 100 energie) a umí říct, jestli má ještě sílu.
# Třída Osoba je hotová, nic na ní neměň.

class Osoba:
    def __init__(self, jmeno, energie=100):
        self.jmeno = jmeno
        self.energie = energie

    def __str__(self):
        return f"{self.jmeno} (energie: {self.energie})"

    def ma_silu(self):
        return self.energie > 0

    def unav(self, kolik):
        self.energie = max(0, self.energie - kolik)

    def posilni(self, kolik):
        self.energie = min(100, self.energie + kolik)

# Napiš dva potomky třídy Osoba:
#    - Trenerka má metodu potrap, která dostane jinou osobu (cil).
#      Vypíše, kdo trénuje a kdo cvičí, a cíli ubere 20 energie jeho
#      metodou unav,
#    - Kucharka má metodu uvar, která dostane osobu (cil). Vypíše, kdo
#      vaří a kdo dostane porci, a cíli přidá 15 energie jeho metodou
#      posilni.

class Trenerka(Osoba):
    def potrap(self, cil):
        print(f"{self.jmeno} trenuje, {cil.jmeno} cvici")
        cil.unav(20)

class Kucharka(Osoba):
    def uvar(self, cil):
        print(f"{self.jmeno} vari, {cil.jmeno} dostane porci")
        cil.posilni(15)

#    Pak vytvoř trenérku Hanu a kuchařku Pavlu...

hana = Trenerka("Hana")
pavla = Kucharka("Pavla")

#    ... a zahraj tohle:
#    Hana dvakrát potrápí Pavlu, Pavla uvaří sama sobě a pak ji Hana
#    trápí, dokud má Pavla sílu. Nakonec obě vypiš.
#
#      Hana trénuje, cvičí Pavla
hana.potrap(pavla)
#      Hana trénuje, cvičí Pavla
hana.potrap(pavla)
#      Pavla vaří, porci dostane Pavla
pavla.uvar(pavla)
#      Pavla (energie: 75)
print(pavla)
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla

while pavla.ma_silu():
   hana.potrap(pavla)

#      Hana (energie: 100)
print(hana)
#      Pavla (energie: 0)
print(pavla)
