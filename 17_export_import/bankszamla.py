class Bankszamla:
    def __init__(self, tulajdonos, egyenleg, tranzakcio):
        self.tulajdonos = tulajdonos
        self.egyenleg = egyenleg
        self.tranzakciok = tranzakcio

    def szamlaadatok_kiirasa(self):
            print(f"A tulajdonos {self.tulajdonos} Az egyenleg pedig: {self.egyenleg} ft")