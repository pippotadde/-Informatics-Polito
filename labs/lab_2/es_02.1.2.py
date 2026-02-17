# Richiesta di input per le resistenze
while True:
    try:
        resistenza1 = float(input("Inserisci il valore della resistenza 1: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

while True:
    try:
        resistenza2 = float(input("Inserisci il valore della resistenza 2: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

while True:
    try:
        resistenza3 = float(input("Inserisci il valore della resistenza 3: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

# Calcolo della resistenza in parallelo
resistenza_parallelo = (resistenza1 * resistenza2) / (resistenza1 + resistenza2)

# Calcolo della resistenza totale
resistenza_totale =  resistenza_parallelo + resistenza3

# Stampa del risultatod
print("la reistenza totlae è: ", resistenza_totale)