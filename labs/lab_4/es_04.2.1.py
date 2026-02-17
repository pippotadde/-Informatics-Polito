import random       # importo libreria ramìndom per generare numeri random
# Definisco le variabile e li assegno un valore casule tra (minimo, massimo)
biglie = random.randint(10, 100)
inizio = random.randint(0, 1)
difficolta = random.randint(0, 1)

# Stampo regole gioco
print("Il gioco di Nim")
print("Regole:")
print("A turno bisopgna togliere un numero di biglie da un sachetto pieno tra un numero casuale fra 10 e 100")
print("Si finisce quando le bigle nel sacchetto sono 1.  Perde chi fa l'ultima mossa.")
# Stampa informazioni in base alla variabile
if inizio == 1:
    print("Inizi tu.")
else:
    print("Computer inizia")
# Stampa informazioni in base alla variabile
if difficolta == 1:
    print("Difficoltà difficile")
else:
    print("Difficoltà facile")

# Funzione per verifica validità valori
def numero_valido(numero):         
    if 1 <= numero <= (biglie / 2): # Il numero è compreso tra 1 e la metà delle biglie nel sacchetto allora è valido
        return True
    else:
        return False       

def computer(): # Funzione turno utente
    global biglie                   # Global serve per modificare variali nelle funzioni
    if difficolta == 0:             # Se difficoltà è uguale a 0 allora modalità facile
        biglie_com = random.randint(1, (biglie // 2)) # Scelta numero casuale 
        if numero_valido(biglie_com):       # Manda biglie_com alla funzione numero_valido, se è valida allora
            biglie -= biglie_com            # togli biglie_com da biglie
    elif difficolta == 1:           # Se difficoltà è uguale a 1 allora modalità difficile
        mosse = [3, 7, 15, 31, 63]      # Mosse possibile
        for mossa in mosse:             # Verifica per ogni mossa in mosse quale mossa
            if (biglie - mossa) % (mossa * 2) == 0: # Se biglie - mossa (corrrente) diviso mosssa alla seconda da resto uguale a 0
                biglie_com = mossa                      # Assegna a biglie_com la mossa corrente
                break                                   # E rompi ciclo for 
            elif biglie == 1:                           # Se biglie uguale a 1 
                biglie_com = 1
                break                    
            else: 
                biglie_com = random.randint(1, (biglie // 2)) # Altrimenti scegli un numero casuale valido
                break
        biglie -= biglie_com               # togli biglie_com da biglie 
    print(f"Il computer ha tolto {biglie_com} biglie.")
    print("Fine Computer turno.")

def utente(): # Funzione turno utente
    global biglie # Modificare variabile dentro funzione
    while True:  # Continua a richiedere l'input finché l'utente fornisce un numero valido
        biglie_ute = int(input("Inserire il numero di biglie da togliere: "))  # Input utente per le biglie da togliere
        if numero_valido(biglie_ute):  # Se l'input è valido
            biglie -= biglie_ute  # Sottrai biglie_ute da biglie
            print(f"Hai tolto {biglie_ute} biglie.")
            break  # Esci dal ciclo while quando l'input è valido
        else:
            print("Input non valido. Inserisci un numero più basso e valido.")

def gioco():
    global inizio, biglie   # Global serve per modificare varibili nelle funzioni
    while biglie > 1:      # Continua (True) finchè ci sono piu di 0 biglie
        if inizio == 1:   # Se inizioo uagle a 1 è turno utente
            utente()        # Richiamo funzione utente
            if biglie < 1: # Se (in turno utente) biglie è ugale a 1
                return False     # allora  gioco è vero
            inizio = 0      # Imposto inizio uguale a 0 per cambiare turno a computer
        if inizio == 0:   # Se inizio uguale a 0 è  turno computer
            computer()      # Richiamo funzione computer
            if biglie < 1:  # Se (in turno computer) biglie è ugale a 1
                return True    # allora  gioco è falso
            inizio = 1      #  Imposto inizio uguale a 1 per cambiare turno a utente


risultato = gioco() # Se gioco è vero (o falso), allora alche risultato è vero (o falso)
if risultato: # Se variabile risultato è vero allora stampa hai vinto.
    print("Hai vinto!")
else:
    print("Hai perso!")
