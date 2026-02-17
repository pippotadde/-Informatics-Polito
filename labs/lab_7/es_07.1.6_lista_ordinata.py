from random import *

def main():
    # liste che mi serviranno
    numeri = []
    ordine = []

    for i in range(1, 21):  # ripeti 20 volte
        n = randint(0, 99)  # Utilizza randint per generare numeri casuali interi da 0  a 99
        numeri.append(n)    # Aggiungi n alla lista numeri

    ordine = sorted(numeri)     # Funzione per generegare lista ordinata
    #numeri.sort()              # Metodo per ordinare la lista numeri

    # stampa
    print(f"La frequenza generate è: {numeri}") 
    print(f"La frequenza ordinata è: {ordine}")

if __name__ == "__main__":
    main()