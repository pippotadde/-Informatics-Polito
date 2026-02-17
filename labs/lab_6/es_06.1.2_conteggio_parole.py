# Inizializzazione del contatore
n = 0

# Funzione per contare le parole nella stringa
def count_words(stringa):
    global n 
    n = len(stringa.split())  # Conta il numero di parole nella stringa
    return n           # rotina n alla funzione

# Input da parte dell'utente
stringa = input("Inserire una stringa da analizzare? ")

# Chiamata della funzione per contare le parole
count_words(stringa)

# Verifica e stampa del risultato
if n > 0:
    print(f"{stringa} contiene {n} parole.")
else:
    print("Non contiene parole.")
