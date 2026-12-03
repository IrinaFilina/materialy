# Cvičení 5 – Slovníky
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš funkci preloz, která má na vstupu větu a slovník s překlady.
#    Vrátí větu přeloženou slovo po slově. Slova, která ve slovníku
#    nejsou, nechá, jak jsou. Velikost písmen ve větě nehraje roli.
#
#    Pak se zeptej na větu a vypiš její překlad. Větu piš bez tečky
#    a čárek.
#
#      Věta: Kočka pije mléko
#      cat drinks milk
#
#      Věta: pes jí knedlík
#      dog eats knedlík

slovnik = {
    "pes": "dog",
    "kočka": "cat",
    "jí": "eats",
    "pije": "drinks",
    "mléko": "milk",
    "maso": "meat",
    "a": "and",
}

def preloz (veta, slovnik):
    prelozena = []
    for slovo in veta.lower().split():
        if slovo in slovnik:
             prelozena.append(slovnik[slovo])
        else:
             prelozena.append(slovo)
    return " ".join(prelozena)


veta = input("Zadej vetu:")
print(preloz(veta,slovnik))