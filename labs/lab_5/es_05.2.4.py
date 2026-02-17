# Dichiarazione delle costanti
V = 40       # Tensione di alimentazione
R0 = 20      # Resistenza fissa
RS = 8       # Resistenza variabile

# Parametri di iterazione
n = 0.01     # Fattore di incremento per la resistenza variabile
delta = 0.01 # Passo di incremento
p = 0        # Variabile per la potenza
potenza = 0  # Variabile per la massima potenza ottenuta

# Ciclo while finche n è sia minore di 2
while n < 2:
    # Calcolo della potenza in base alla formula
    p = RS * (((n * V) / ((n * n * R0) + RS)) ** 2)

    # Confronto con la massima potenza finora ottenuta
    if p > potenza:
        potenza = p
    
    # Incremento di n
    n += delta

# Stampare il risultato finale
print(f"La massima potenza è pari a: {potenza} e si ottiene con il rapporto: {round(n)}")
