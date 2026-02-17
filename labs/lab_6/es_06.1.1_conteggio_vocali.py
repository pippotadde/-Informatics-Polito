# Lista delle vocali da cercare
lista = ["a", "e", "i", "o", "u"]

# Inizializzazione del contatore
n = 0

# Funzione per contare le vocali nella stringa
def count_vowels(stringa):
    global n  # Utilizzo della variabile globale, per utilizzare e modificare n
    for i in lista:
        n = n + stringa.count(i)  # Aggiornamento del contatore
    return n

# Input utente
stringa = input("Inserire una stringa da analizzare? ")

# Chiamata della funzione per contare le vocali
count_vowels(stringa)

# Verifica e stampa del risultato
if n > 0:
    print(f"{stringa} contiene {n} vocali.")
else:
    print(f"{stringa} non contiene vocali.")
