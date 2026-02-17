# Definizione della funzione per mappare i caratteri romani ai corrispondenti valori decimali
def libreria_numeri_romani(n):
    if n == "I":
        return 1
    elif n == "V":
        return 5
    elif n == "X":
        return 10
    elif n == "L":
        return 50
    elif n == "C":
        return 100
    elif n == "D":
        return 500
    elif n == "M":
        return 1000
    else:
        return 0  # Ritorna 0 se il carattere non è valido

# Definizione della funzione per convertire numeri romani in decimali
def convertitore_numeri_romani(numero_romano):
    t = 0  # Inizializzazione del totale
    prev_value = 0  # Inizializzazione del valore precedente

    # Iterazione sui caratteri del numero romano in ordine inverso
    for n in reversed(numero_romano):
        value = libreria_numeri_romani(n)  # Ottieni il valore decimale del carattere

        # Aggiornamento del totale in base alle regole della numerazione romana
        if value < prev_value:
            t -= value
        else:
            t += value

        prev_value = value

    return t

# Input da parte dell'utente
numero_romano = input("Inserire numero romano da convertire: ").upper()

# Conversione e stampa del risultato
risultato = convertitore_numeri_romani(numero_romano)
if risultato != 0:
    print(f"Il numero decimale corrispondente a {numero_romano} è: {risultato}")
else:
    print("Input non valido. Assicurati di inserire un numero romano valido.")
