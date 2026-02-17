# Funzione per stampare la disposizione dei posti
def stampa(posti):
    for i in posti:
        if i:
            print("X", end=" ")  # Stampa "X" se il posto è occupato (True)
        else:
            print("_", end=" ")  # Altrimenti, stampa "_"
    print()  # Stampa una nuova linea alla fine

# Funzione per calcolare il riempimento dei posti
def riempimento(n, posti):
    occupati = [i for i in range(n) if posti[i]]  # Lista degli indici occupati inizializzata con gli indici dei posti occupati
    while True:
        # Variabili utili per tracciare la sequenza vuota più lunga
        posizione = -1  # Memorizza la posizione del posto occupato
        lunghezza_massima = 0  # Traccia la lunghezza di posti vuoti consecutivi
        inizio = -1  # Inizio della sequenza vuota
        fine = -1  # Fine della sequenza vuota
        ultima_posizione = -1  # Posizione dell'ultima sequenza vuota

        # Scorre tutti gli indici dei posti e uno fittizio n alla fine
        for i in range(n + 1):
            # Se il posto è libero (True) o si è raggiunta la fine della lista
            if posti[i] or i == n:
                # Calcola la lunghezza corrente della sequenza vuota
                lunghezza_corrente = i - ultima_posizione - 1
                # Se la lunghezza corrente della sequenza vuota è maggiore della lunghezza massima trovata finora
                if lunghezza_corrente > lunghezza_massima:
                    lunghezza_massima = lunghezza_corrente
                    inizio = ultima_posizione + 1  # Aggiorna l'inizio della sequenza vuota
                    fine = i  # Aggiorna la fine della sequenza vuota
                ultima_posizione = i  # Aggiorna la posizione dell'ultima sequenza vuota

        # Se è stata trovata una sequenza vuota
        if inizio != -1 and fine != -1:
            posizione = inizio + lunghezza_massima // 2  # Calcola la posizione in cui assegnare il posto, al centro della sequenza vuota
            posti[posizione] = True  # Assegna il posto
            stampa(posti)  # Stampa la disposizione aggiornata dei posti
        else:
            break  # Se non ci sono posti vuoti, esce dal ciclo

        # Condizione di uscita: tutti i posti sono occupati
        if posti == [True] * n:
            break

# Funzione principale
def main():
    x = []  # Variabile inutilizzata
    s = " "  # Variabile inutilizzata
    posti = []  # Lista per la disposizione dei posti

    # Input utente per il numero di posti auto
    while True:
        try:
            n = int(input("Enter numero di posti auto: "))
            if n > 0:
                break
        except ValueError:
            print("Inserire un valore valido. ")

    posti = [False] * n  # Creazione della lista dei posti, inizialmente tutti liberi

    riempimento(n, posti)  # Chiamata alla funzione di riempimento dei posti

if __name__ == "__main__":
    main()
