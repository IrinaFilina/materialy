# Cvičení 4 – Slovníky
# Doplň kód pod zadání a soubor spusť (Run).

# Telefonní seznam. Ptej se "Jméno: ", dokud uživatel nenapíše "konec".
#    - Jméno uprav, ať projde i " anna" nebo "ANNA".
#    - Prázdné jméno přeskoč a zeptej se znovu.
#    - Když jméno v seznamu je, vypiš číslo.
#    - Když není, zeptej se "Číslo: " a ulož si ho.
#    Na konci vypiš celý seznam, každé jméno na vlastní řádek.
#
#      Jméno: anna
#      602 111 222
#      Jméno: Eva
#      Číslo: 777 555 666
#      Jméno: EVA
#      777 555 666
#      Jméno: konec
#      Anna: 602 111 222
#      Petra: 731 333 444
#      Eva: 777 555 666

telefony = {"Anna": "602 111 222", "Petra": "731 333 444"}
print(telefony)

while True:
    jmeno = input("Zadej jmeno:").strip().lower()
    if jmeno == "konec":
        break
    if jmeno == "":
            continue
    jmeno = jmeno.title()
    if jmeno in telefony:
         print(f"Cislo: {jmeno} - ", telefony[jmeno])
    else:
         print("Cislo nemame v seznamu")
         telefony[jmeno] = input("Číslo: ").strip()
print(telefony)