def matrice(numeri):
    # Crea una matrice 4x4 a partire da una lista di 16 numeri
    matrice = [[numeri[i + j] for i in range(4)] for j in range(4)]

    return matrice

def somma_matrice(matrice):
    # Calcola la somma delle righe
    somma_righe = [sum(riga) for riga in matrice]

    # Calcola la somma delle colonne
    somma_colonne = [sum(colonna) for colonna in zip(*matrice)]

    # Calcola la somma delle diagonali
    somma_diagonale_principale = sum([matrice[i][i] for i in range(len(matrice))])
    somma_diagonale_secondaria = sum([matrice[i][-i-1] for i in range(len(matrice))])
    somma_diagonali = [somma_diagonale_principale, somma_diagonale_secondaria]

    return somma_righe, somma_colonne, somma_diagonali

def main():
    # Chiede all'utente di inserire 16 numeri, uno per uno
    numeri = []
    while len(numeri) < 16:
        try:
            numeri.append(int(input("Inserire numero matrice: ")))
        except ValueError:
            print("Inserisci un numero valido.")

    # Calcola la somma di tutte le righe, le colonne e le diagonali
    somma_righe, somma_colonne, somma_diagonali = somma_matrice(numeri)

    # Verifica che le somme siano tutte uguali
    if all(x == somma_righe[0] for x in somma_righe):
        print("Le somme sono uguali.")
    else:
        print("Le somme non sono uguali.")

if __name__ == "__main__":
    main()
