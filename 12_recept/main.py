osszetevok = []
uj_osszetevok =""

print("Összetevők megadása - kilépéshez használd a 'kilépés' szót")

while uj_osszetevok != "kilépés":
    uj_osszetevok = input("Adj meg egy összetevőt: ")

    if uj_osszetevok != "" and uj_osszetevok != "kilépés":
        osszetevok.append(uj_osszetevok)
        print(osszetevok)

print()
print("A végső összetevők listája")
print(osszetevok)