# Ciclo per richiedere l'input dell'utente per il primo numero intero
while True:
    try:
        NUMERO_1 = int(input("Inserisci il primo numero intero: "))
        break
    except ValueError:
        print("Inserisci un numero intero valido.")

# Ciclo per richiedere l'input dell'utente per il secondo numero intero
while True:
    try:
        NUMERO_2 = int(input("Inserisci il secondo numero intero: "))
        break
    except ValueError:
        print("Inserisci un numero intero valido.")

# Creazione di una lista contenente i due numeri interi
lista = [NUMERO_1, NUMERO_2]

# Calcolo delle operazioni
somma = NUMERO_1 + NUMERO_2
differenza = NUMERO_1 - NUMERO_2
prodotto = NUMERO_1 * NUMERO_2
valore_medio = (NUMERO_1 + NUMERO_2) / 2
distanza = abs(NUMERO_1 - NUMERO_2)

# Stampa dei risultati
print("La somma è:", somma)
print("La differenza è:", differenza)
print("Il prodotto è:", prodotto)
print("Il valore medio è:", valore_medio)
print("La distanza è:", distanza)
print("Il valore massimo è:", max(lista))
print("Il valore minimo è:", min(lista))