# Funzione prime per verfica se è numero primo
def prime(numero):
    if numero <= 1: 
        return False
    for i in range(2, numero - 1): # Ciclo incrementa i da 2 a "numero -1"
        if numero % i == 0: # Se numero diviso i attuale da resto 0 è falso
            return False
        else: 
            return True


# Input valore numero
while True:
    try:
        numero = int(input("Inserisci un numero intero: "))
        break
    except ValueError:
        print("Inserire un numero.")

# Richiama funzione prime, se ritorna vero è primo se no non è primo.
if prime(numero):
    print(numero, " è un numero primo.")
else:
    print(numero, " non è un numero primo.")