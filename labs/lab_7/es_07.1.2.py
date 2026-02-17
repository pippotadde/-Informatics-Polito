from random import *
inverso = []
n_i_pari = []
n_pari = []
numeri = []
n = 0

for i in range(1, 10):    # ripeti 10 volte 
    n = randint(1, 100)         # Utilizza randint per generare numeri casuali interi
    numeri.append(n)                # aggiunge n alla lista numeri

    if n % 2 == 0:              # se n diviso 2 da resto 0
        n_pari.append(n)            # allora aggiungi numeri pari

for i in range(len(numeri)):  # per tutte le posizioni dei numeri
    if i % 2 == 0:                  # se la posizione i diviso 2 da resto 0
        n_i_pari.append(numeri[i])      # aggiungi il numero alla posione i all lista delle posizioni pari


inverso = numeri[::-1]          # inverti lista numeri

# stampa
print(f"Numeri indice_pari lista numeri: {n_i_pari}")
print(f"Numeri_pari lista numeri: {n_pari}")
print(f"Tutti i numeri lista numeri: {numeri}")
print(f"Primo valore di lista numeri: {numeri[0]}")     #  stampa primo valore lista
print(f"Ultimo valore di lista numeri: {numeri[-1]}")   #  stampa ultimo valore lista
print(f"Valori della lista invertiti: {inverso}")
