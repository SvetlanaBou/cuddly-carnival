import random

# Arvotaan kolminumeroinen koodi (0-9)
koodi1 = ""
for i in range(3):
    koodi1 += str(random.randint(0, 9))

# Arvotaan nelinumeroinen koodi (1-6)
koodi2 = ""
for i in range(4):
    koodi2 += str(random.randint(1, 6))

# Tulostetaan koodit
print("Arvotut koodit:")
print(f"Kolminumeroinen koodi (0-9): {koodi1}")
print(f"Nelinumeroinen koodi (1-6): {koodi2}")