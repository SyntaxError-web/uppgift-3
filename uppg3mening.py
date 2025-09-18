# Program som läser in en mening, räknar ord och skriver ut första och sista ordet

# 1. Läs in en mening från användaren
mening = input("Skriv en mening med minst två ord: ")

# 2. Dela upp meningen i en lista av ord med split()
ord_lista = mening.split()

# 3. Räkna antalet ord
antal_ord = len(ord_lista)

# 4. Hämta första och sista ordet med indexering
forsta_ord = ord_lista[0]
sista_ord = ord_lista[-1]

# 5. Skriv ut resultaten på ett tydligt sätt
print("Antal ord i meningen:", antal_ord)
print("Första ordet:", forsta_ord)
print("Sista ordet:", sista_ord)