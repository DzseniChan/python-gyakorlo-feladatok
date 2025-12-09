import bankszamla as bankszamlaKezelo
import segito_fuggvenyek as segitoFuggvenyekKezelo

feri_bankszamlaja = bankszamlaKezelo.Bankszamla("Feri", 25000, [20000, -15000, -2000, 25000, -5000])


feri_bankszamlaja.szamlaadatok_kiirasa()

segitoFuggvenyekKezelo.tranzakciok_megjelenitese(feri_bankszamlaja.tranzakciok)

segitoFuggvenyekKezelo.teljes_kiadas(feri_bankszamlaja.tranzakciok)
