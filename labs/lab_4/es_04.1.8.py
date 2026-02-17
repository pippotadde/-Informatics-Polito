# Definizione della funzione per trovare numeri adiacenti duplicati
def trova_duplicati_adiacenti(numeri):
    # Inizializzazione della lista dei numeri duplicati
    duplicati = []
    # Inizializzazione della sequenza corrente di numeri
    sequenza_corrente = []
    
    # Itera attraverso la lista di numeri
    for numero in numeri:
        # Verifica se la sequenza corrente è vuota o se il numero è uguale all'ultimo elemento della sequenza
        if not sequenza_corrente or numero == sequenza_corrente[-1]:
            # Aggiungi il numero corrente alla sequenza
            sequenza_corrente.append(numero)
        else:
            # Verifica se la sequenza corrente contiene più di un numero duplicato
            # e se l'ultimo numero nella sequenza non è già stato aggiunto ai duplicati
            if len(sequenza_corrente) > 1 and sequenza_corrente[-1] not in duplicati:
                # Aggiungi il numero duplicato ai duplicati
                duplicati.append(sequenza_corrente[-1])
            # Resetta la sequenza corrente con il numero corrente
            sequenza_corrente = [numero]
    
    # Verifica se l'ultima sequenza corrente contiene duplicati
    # e se l'ultimo numero nella sequenza non è già stato aggiunto ai duplicati
    if len(sequenza_corrente) > 1 and sequenza_corrente[-1] not in duplicati:
        # Aggiungi l'ultimo numero duplicato ai duplicati
        duplicati.append(sequenza_corrente[-1])
    
    # Restituisci la lista dei numeri duplicati
    return duplicati

# lista dei numeri
numeri = []

# Ciclo per l'input dei numeri
while True:
    numero = input("Inserisci un numero (stringa vuota per terminare): ")
    if numero == " ":
        break
    numeri.append(int(numero) )

# Chiamata alla funzione per trovare i numeri duplicati adiacenti
duplicati = trova_duplicati_adiacenti(numeri)

# Verifica se ci sono numeri duplicati e stampa il risultato
if duplicati:
    print("Numeri adiacenti duplicati:", " ".join(map(str, duplicati)))
else:
    print("Nessun numero adiacente duplicato trovato.")
