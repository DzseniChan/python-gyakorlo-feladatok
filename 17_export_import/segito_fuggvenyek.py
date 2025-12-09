def tranzakciok_megjelenitese(tranzakciok):
    for tranzakcio in tranzakciok:
        print(f"{tranzakcio}ft értékű tranzakcio")

def teljes_kiadas (tranzakciok):
    kiadasok_osszege = 0
    for tranzakcio in tranzakciok:
        if tranzakcio < 0:
            kiadasok_osszege +=tranzakcio
    print(f"A teljes kiadások összege:{kiadasok_osszege}ft")