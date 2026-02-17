# Inizializzazione del saldo finale del conto
conto_f = 0

# Funzione per calcolare il saldo del conto dopo un numero di anni
def conto(anni, saldo, tasso):
    global conto_f
    for i in range(anni):
        conto_f += saldo * tasso  # Aggiorna il saldo del conto
    return conto_f

# Input per il numero di anni
while True:
    try:
        anni = int(input("Inserire anni: "))
        if anni > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Input per il saldo iniziale
while True:
    try:
        saldo = float(input("Inserire saldo iniziale: "))
        if saldo > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Input per il tasso d'interesse
while True:
    try:
        tasso = float(input("Inserire tasso d'interesse: "))
        if tasso > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Calcolo del saldo finale del conto
conto_f = conto(anni, saldo, tasso)

# Output del risultato
print(f"Il saldo del tuo conto dopo {anni} anni è: {conto_f}")
