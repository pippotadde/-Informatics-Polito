import math

# Parametri del Tecnezio-99
tempo = 6  # emivita espressa in ore

# Chiede all'utente la quantità iniziale di Tecnezio-99
A0 = float(input("Inserisci la quantità iniziale di Tecnezio-99 nel corpo del paziente: "))

# Calcola il tasso di decadimento (lambda) utilizzando la formula data
lambda_ = math.log(2) / (tempo * 0.5)

# Stampa l'intestazione del risultato
print("\nOre | Quantità relativa di Tecnezio-99 nel corpo")

# Calcola e stampa la quantità relativa per ciascuna ora nelle 24 ore successive
for t in range(25):  # considera fino alla 25esima ora esclusa
    a = A0 * math.exp(-lambda_ * t)
    print(f"{t:3d} | {a:.5f}") # print in modo ordinato i risultati.
