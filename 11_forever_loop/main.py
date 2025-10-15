szam = 0

while True:
    print (f"A szám jelenlegi értéke:{szam}")
    bevitel = input("Mennyivel változtassuk a számot? [k =kilépés] ")
    if bevitel == "k":
        break
    else:
        szam += int(bevitel)

print(f"A szám végső értéke:{szam}")