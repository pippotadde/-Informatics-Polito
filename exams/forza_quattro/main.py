def game():
    G1 = []
    G2 = []
    mosse = []
    conteggio = 0
    try:
        with open("mosse.txt", "r") as f:
            for line in f:
                conteggio += 1
                giocaotre, mossa = line.strip("\n").split(" ")
                mossa = int(mossa) + 1
                if mossa in mosse:
                    riga = mosse.count(mossa)
                    pedina = ((riga+1), mossa)
                    mosse.append(mossa)
                else:
                    pedina = (1, mossa)
                    mosse.append(mossa)
                
                if giocaotre == "G1":
                    G1.append(pedina)
                    t = 1
                    stampa(G1, G2 ,t)
                    check_win(G1, giocaotre, conteggio)
                elif giocaotre == "G2":
                    G2.append(pedina)
                    t = 2
                    stampa(G1, G2 ,t)
                    check_win(G2, giocaotre, conteggio)
                else:
                    print("Errore, giocatore non valido.")

    except FileNotFoundError or FileExistsError as e:
        print(f"Eorre nel file {e.filename}")
    return(G1, G2)

def stampa(g1, g2, t):
    print()
    if t == 1:
        print("Turno Giocatore 1: ")
    else:
        print("Turno Giocatore 2: ")
    for i in range(6, 0, -1):
        for j in range(1, 8):
            if (i, j) in g1:
                print(' o ', end='')
            elif (i, j) in g2:
                print(' x ', end='')
            else:
                print(' - ', end='')
        print() 

def check_win(g, giocatore, conteggio):
    winning_conditions_orizzontali = [
        [(i, j), (i, j + 1), (i, j + 2), (i, j + 3)]
        for i in range(1, 7)  # 6 righe
        for j in range(1, 4)  # 4 colonne consecutive possibili
    ]

    # Condizioni verticali: vittoria se ci sono quattro pedine consecutive sulla stessa colonna.
    winning_conditions_verticali = [
        [(i, j), (i + 1, j), (i + 2, j), (i + 3, j)]
        for i in range(1, 4)  # 4 righe consecutive possibili
        for j in range(1, 8)  # 7 colonne
    ]

    # Condizioni diagonali (da sinistra a destra): vittoria se ci sono quattro pedine consecutive su una diagonale ascendente.
    winning_conditions_diagonali_ascendenti = [
        [(i, j), (i + 1, j + 1), (i + 2, j + 2), (i + 3, j + 3)]
        for i in range(1, 4)  # Righe 1-3 (alto)
        for j in range(1, 5)  # Colonne 1-4 (diagonali di lunghezza 4 possibili)
    ]

    # Condizioni diagonali (da destra a sinistra): vittoria se ci sono quattro pedine consecutive su una diagonale discendente.
    winning_conditions_diagonali_discendenti = [
        [(i, j), (i + 1, j - 1), (i + 2, j - 2), (i + 3, j - 3)]
        for i in range(1, 4)  # Righe 1-3 (alto)
        for j in range(4, 8)  # Colonne 4-7 (diagonali di lunghezza 4 possibili)
    ]

    # Unione di tutte le condizioni di vittoria
    all_winning_conditions = (
        winning_conditions_orizzontali
        + winning_conditions_verticali
        + winning_conditions_diagonali_ascendenti
        + winning_conditions_diagonali_discendenti
    )

    # Verifica se una delle condizioni di vittoria è soddisfatta
    for condition in all_winning_conditions:
        if all(coord in g for coord in condition):
            print()
            print(f"Ha vinto {giocatore} in {conteggio} mosse.")
            exit()

    if conteggio == 42:  # Se la griglia è piena e nessuno ha vinto
        print()
        print("Pareggio!")
        exit()
    
def main():
    game()
    print()

if __name__ == "__main__":
    main()