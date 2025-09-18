# Skapa en tom lista för de binära talen
binära_lista = []

# Läs in tre heltal från användaren
for i in range(3):
    tal = int(input(f"Skriv in heltal {i+1}: "))
    # Omvandla talet till binär form och lägg till i listan
    binära_lista.append(bin(tal))

# Skriv ut listan med binära representationer
print("Binära representationer:", binära_lista)