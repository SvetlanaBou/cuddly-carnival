leiviskat = float(input("Anna leiviskät: "))
naulat = float(input("Anna naulat: "))
luodit = float(input("Anna luodit: "))

LUOTI_GRAMMOINA = 13.3
NAULA_LUOTEINA = 32
LEIVISKA_NAULOINA = 20

kokonaisgrammat = (leiviskat * LEIVISKA_NAULOINA * NAULA_LUOTEINA * LUOTI_GRAMMOINA) + \
                  (naulat * NAULA_LUOTEINA * LUOTI_GRAMMOINA) + \
                  (luodit * LUOTI_GRAMMOINA)

kilogrammat = int(kokonaisgrammat // 1000)
grammat = kokonaisgrammat % 1000

print(f"Massa nykymittojen mukaan:")
print(f"{kilogrammat} kilogrammaa ja {grammat:.2f} grammaa")