# Richiesta all'utente di inserire un punteggio numerico compreso tra 0.0 e 4.0
while True:
    try:
        punteggio = float(input("Inserisci il punteggio (tra 0.0 e 4.0): ")) # Input
        if 0.0 <= punteggio <= 4.0: # Se il numero è compreso tra 0.0 e 4.0
            break # Rompe il ciclo
        else:
            print("Il punteggio deve essere compreso tra 0.0 e 4.0. Riprova.")
    except ValueError: # È vero (per ciclo) se l'input genera un errore (se si inserisce una lettera)
        print("Inserisci un valore numerico valido.")

# Ottenere il voto in base al punteggio
if punteggio >= 4.0:
    voto = 'A'
elif punteggio >= 3.7:
    voto = 'A-'
elif punteggio >= 3.3:
    voto = 'B+'
elif punteggio >= 3.0:
    voto = 'B'
elif punteggio >= 2.7:
    voto = 'B-'
elif punteggio >= 2.3:
    voto = 'C+'
elif punteggio >= 2.0:
    voto = 'C'
elif punteggio >= 1.7:
    voto = 'C-'
elif punteggio >= 1.3:
    voto = 'D+'
elif punteggio >= 1.0:
    voto = 'D'
else:
    voto = 'F'

# Stampa il risultato
print(f"Il tuo voto è {voto}")