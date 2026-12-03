TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.''',
]

user_password = {"bob": "123", "ann": "pass123", "mike": "password123", "liz": "pass123"}
user = input("Zadej uživatelské jméno: ")
password = input("Zadej heslo: ")

if user in user_password and user_password[user] == password:
    print("-"*30)
    print("Ahoj", user, "můžeš analyzovat texty")
elif user in user_password and user_password[user] != password:
    print("Není zadané správné uživatelské jméno nebo heslo, ukončuji")
    exit()
else:
    print("nejsi registrovaný, ukončuji")
    exit()

pocet_textu = len(TEXTS)
if pocet_textu == 1:
    print("Máme", pocet_textu, "text k analýze")
elif pocet_textu > 4:
    print("Máme", pocet_textu, "textů k analýze")
else:
     print("Máme", pocet_textu, "texty k analýze")

print("-"*30)

cislo_textu = input("Zadej číslo textu mezi 1 a " + str(pocet_textu) + ": ")

if not cislo_textu.isnumeric():
    print("Není zadáno číslo, ukončuji program!")
    exit()

cislo_textu = int(cislo_textu)
if cislo_textu > pocet_textu or cislo_textu < 1:
        print("Číslo je mimo rozsah, ukončuji program!")
        exit()
else:
        print("Jdeme na analýzu textu")

print("-"*30)

vybrany_text = TEXTS[cislo_textu - 1]
pocet_slov = len(vybrany_text.split())

velka_pismena = 0
velka_slova = 0
mala_pismena = 0
cisla = 0
soucet_cisel = 0
pocet_znaku = {}

for slovo in vybrany_text.split():
    if slovo.istitle():
        velka_pismena += 1
    if slovo.isupper():
        velka_slova += 1
    if slovo.islower():
        mala_pismena += 1
    if slovo.isnumeric():
        cisla += 1
        soucet_cisel += int(slovo)
    if len(slovo) in pocet_znaku:
        pocet_znaku[len(slovo)] += 1
    else:
        pocet_znaku[len(slovo)] = 1

print("Ve vybraném textu je:", pocet_slov, "slov")
print("Ve vybraném textu je:", velka_pismena, "slov s velkým písmenem na začátku")
print("Ve vybraném textu je:", velka_slova, "slov psaným velkými písmeny")
print("Ve vybraném textu je:", mala_pismena, "slov psaným malými písmeny")
print("Ve vybraném textu je:", cisla, "čísel")
print("Ve vybraném textu je součet všech čísel:", soucet_cisel)

print("-" * 30)
print("LEN", "|", "OCCURRENCES", "|", "NR.")
print("-" * 30)
for delka, pocet in sorted(pocet_znaku.items()):

    print (" " * (3 - len(str(delka))) + str(delka), "|", "*" * pocet + " " * (max(pocet_znaku.values()) - pocet), "|", 
           " " * (len(str(max(pocet_znaku.values()))) - len(str(pocet))), pocet, sep="")