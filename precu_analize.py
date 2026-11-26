import random

print("=" * 35)
print("PRECU CENU ANALIZE")
print("=" * 35)

preces = []
cenas = []

for i in range(3):
    prece = input(f"Ievadi {i + 1}. preces nosaukumu: ")
    cena = float(input("Ievadi preces cenu EUR: "))

    if cena > 0:
        preces.append(prece)
        cenas.append(cena)
    else:
        print("Kluda! Cenai jabut lielakai par 0!")

if len(cenas) == 0:
    print("Nav nevienas derigas preces!")
else:
    kopeja_cena = sum(cenas)
    videja_cena = kopeja_cena / len(cenas)
    augstaka_cena = max(cenas)
    zemaka_cena = min(cenas)

    if kopeja_cena >= 100:
        kategorija = "Dargs pirkums"
    elif kopeja_cena >= 50:
        kategorija = "Videji dargs pirkums"
    else:
        kategorija = "Lets pirkums"

    izveleta_prece = random.choice(preces)

    print("\n" + "=" * 35)
    print("PRECU CENU ATSKAITE")
    print("=" * 35)

print("=" * 35)
print("PRECU CENU ATSKAITE")
print("=" * 35)

for i in range(len(preces)):
        print(f"\t{preces[i]} - {cenas[i]:.2f} EUR")

print(f"\nKopeja cena: \t{kopeja_cena:.2f} EUR")
print(f"Videja cena: \t{videja_cena:.2f} EUR")
print(f"Augstaka cena: \t{augstaka_cena:.2f} EUR")
print(f"Zemaka cena: \t{zemaka_cena:.2f} EUR")

print(f"\nPirkuma kategorija: {kategorija}")
print(f"Nejausi izveleta prece: {izveleta_prece}")
print("=" * 35)