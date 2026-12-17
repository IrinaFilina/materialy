# Bonus 1 – Dědičnost
# Doplň kód pod zadání a soubor spusť (Run).

# Dědit se dá i od potomka. Ovčák je druh psa a pes je druh zvířátka.
#
#    Napiš tři třídy:
#    - Zviratko má jméno a metodu snez, která dostane jídlo a vypíše,
#      že zvířátku chutná,

class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def snez(self, jidlo):
        print(f"{self.jmeno}: Mňam, {jidlo} mi chutná.")

#    - Pes dědí od třídy Zviratko a má metodu zastekej,

class Pes(Zviratko):
    def zastekej(self):
        print(f"{self.jmeno}: Haf!")

#    - Ovcak dědí od třídy Pes a má metodu zazen, která dostane počet

class Ovcak(Pes):
    def zazen(self, pocet):
        print(f"{self.jmeno} zahnal: {pocet} ovci")

#      ovcí a vypíše, kolik jich ovčák zahnal.
#
#    Vytvoř ovčáka Bena a zavolej na něm všechny tři metody. Pak
#    vytvoř obyčejného psa Rexe a pro oba vypiš, jestli jsou instance
#    tříd Zviratko, Pes a Ovcak:
ben = Ovcak("Ben")
rex = Pes("Rex")

print(isinstance(ben, Zviratko)) 
print(isinstance(ben, Pes))  
print(isinstance(ben, Ovcak))  

print(isinstance(rex, Zviratko)) 
print(isinstance(rex, Pes))  
print(isinstance(rex, Ovcak)) 
#
#      Ben: Mňam, kost mi chutná.
ben.snez("kost")
#      Ben: Haf!
ben.zastekej()
#      Ben zahnal 12 ovcí.
ben.zazen(12)
#      Ben je Zviratko: True, Pes: True, Ovcak: True
#      Rex je Zviratko: True, Pes: True, Ovcak: False

def vypis(zvire):
    print(
        f"{zvire.jmeno} je Zviratko: {isinstance(zvire, Zviratko)}, "
        f"Pes: {isinstance(zvire, Pes)}, "
        f"Ovcak: {isinstance(zvire, Ovcak)}"
    )

vypis(ben)
vypis(rex)

#
#    Nakresli si strom tříd jako ve výkladu „Kde Python hledá metodu“.
#    Ve kterých třídách Python postupně hledá metodu snez, když ji
#    zavoláš na Benovi? Odpověz komentářem pod kódem.
