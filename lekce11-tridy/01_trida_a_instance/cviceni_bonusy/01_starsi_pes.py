# Bonus 1 – Třída a instance
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Pes. Konstruktor dostane jméno a věk. Rasa je nepovinná, ======= DONE
#    když ji nikdo nezadá, je "kříženec". ======= DONE
#
#    Pak napiš funkci nacti_psa. Zeptá se na jméno a věk psa a vrátí
#    nový objekt Pes. Na věk se ptá znovu, dokud nedostane číslo, jako
#    nacti_cislo v kině v lekci 10.
#
#    Načti dva psy a vypiš, který je starší:
#
#      Jméno psa: Rex
#      Věk: tři
#      Napiš věk číslem.
#      Věk: 3
#      Jméno psa: Bára
#      Věk: 7
#      Starší je Bára (kříženec), 7 let.

class Pes:
    def __init__(self, jmeno, vek, rasa="kříženec"):
        self.jmeno = jmeno
        self.vek = vek 
        self.rasa = rasa

def nacti_psa ():
    jmeno = input("Zadej jmeno: ").strip()

    while True:
        vek = input("Věk: ").strip()
        if vek.isdigit():
            return Pes(jmeno, int(vek))
        else:
            print("Napiš věk číslem.")

prvni = nacti_psa()
druhy = nacti_psa()

if prvni.vek > druhy.vek:
    starsi = (f"Starsi je {prvni.jmeno}")
elif druhy.vek > prvni.vek:
    starsi = (f"Starsi je {druhy.jmeno}")
else:
    starsi = "Jsou stejnoleta"


print (f"Jmeno prvniho psa je {prvni.jmeno}, jem mu {prvni.vek} let")
print (f"Jmeno druheho psa je {druhy.jmeno}, jem mu {druhy.vek} let")
print (starsi)