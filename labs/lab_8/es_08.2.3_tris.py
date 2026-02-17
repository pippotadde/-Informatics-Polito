def vittoria(game):
    # condizioni di vittoria: con tutti i casi possibili.
    #  se vince giocatore1 ritona 1 
    #  se vince giocatore2 ritona 2
    #  altrimanti ritona 3
    a = 0
    if game[0][0] == game[0][1] == game[0][2] == "X":
        a = 1
        return a
    elif game[1][0] == game[1][1] == game[1][2] == "X":
        a = 1
        return a
    elif game[2][0] == game[2][1] == game[2][2] == "X":
        a = 1
        return a
    elif game[0][0] == game[1][1] == game[2][2] == "X":
        a = 1
        return a
    elif game[2][0] == game[1][1] == game[0][2] == "X":
        a = 1
        return a
    elif game[0][0] == game[1][0] == game[2][0] == "X":
        a = 1
        return a
    elif game[0][1] == game[1][1] == game[2][1] == "X":
        a = 1
        return a
    elif game[0][2] == game[1][2] == game[2][2] == "X":
        a = 1
        return a
    elif game[0][0] == game[0][1] == game[0][2] == "O":
        a = 2
        return a
    elif game[1][0] == game[1][1] == game[1][2] == "O":
        a = 2
        return a
    elif game[2][0] == game[2][1] == game[2][2] == "O":
        a = 2
        return a
    elif game[0][0] == game[1][1] == game[2][2] == "O":
        a = 2
        return a
    elif game[2][0] == game[1][1] == game[0][2] == "O":
        a = 2
        return a
    elif game[0][0] == game[1][0] == game[2][0] == "O":
        a = 2
        return a
    elif game[0][1] == game[1][1] == game[2][1] == "O":
        a = 2
        return a
    elif game[0][2] == game[1][2] == game[2][2] == "O":
        a = 2
        return a
    else:
        a = 3
        return a

def gioco(mosse):
    # crea in game, griglia 3 per 3 peina di "-"
    game = []
    for i in range(0, 3):
        game.append([" - "] * 3)
    
    # a diventa casella corrente
    a = []
    for i in range(1, 4):   # ciclo con i da 1 a 3
        for j in range(1, 4): # ciclo con j da 1 a 
            a = [i, j]  # a assegnazione della casella iterando i e j
            if tuple(a) in mosse:   # se a considerato come tupla (elemento) è in mosse
                if mosse.index(tuple(a)) % 2 == 0:     # altrernando dalla lista mosse una x e latltra a o, in base al ordine di inserimento
                    game[i - 1][j - 1] = "X"    # Se tocca x, sostituisci casella corrente con x
                else:   
                    game[i - 1][j - 1] = "O"    # Se tocca o, sostituisci casella corrente con o

    for i in game:  # stampa tutti elementi (righe) di game
        print(i)
    print()

    # Se dalla funzione vittoria ritorna 1 o 2, allara funzione game ritona True
    if vittoria(game) == 1: # Se dalla funzione vittoria ritona 1, ha vinto Giocatore1
        print("Giocatore1 ha vinto!")
        return True
    elif vittoria(game) == 2: # Se dalla funzione vittoria ritona 2, ha vinto Giocatore2
        print("Giocatore1 ha vinto!")
        raise True
    else:   # atrimenti nessuno ha vinto e condione gioco è Dalse
        return False

# controlla che mossa nnon sia gia stata fatta
def controlla(mossa, mosse):
    if tuple(mossa) in mosse: # se mossa è in lista mosse ritona falso
        return False
    
def main():
    mosse = []
    print(" - IL GIOCO DEL TRIS -  ")

    while True:
        # Turno del giocatore 1
        print("Turno di giocatore 1")
        while True:
            try:
                mossa = input("Inserire coordinate per X (formato: x y): ").split()

                # Verifica che ci siano due coordinate
                if len(mossa) != 2:
                    print("Errore. Inserire esattamente due coordinate.")
                    continue
                else:
                    x, y = int(mossa[0]), int(mossa[1])

                # Verifica che le coordinate siano nell'intervallo corretto
                if not (1 <= x <= 3) or not (1 <= y <= 3):
                    print("Errore. Le coordinate devono essere comprese tra 1 e 3.")
                    continue

                # Altri controlli, ad esempio controlla(mossa)
                if controlla((x, y), mosse):
                    print("Errore. La mossa è già stata fatta.")
                    continue

                # Se tutto è a posto, aggiungi la mossa e visualizza lo stato del gioco
                mosse.append((x, y))

                # Se funzione gioco ritorna vera alla stoppa
                if gioco(mosse):
                    exit()
                break

            except ValueError:
                print("Errore. Inserire valori numerici per le coordinate.")

        # Turno del giocatore 2
        print("Turno di giocatore 2")
        while True:
            try:
                mossa = input("Inserire coordinate per O (formato: x y): ").split()

                # Verifica che ci siano due coordinate
                if len(mossa) != 2:
                    print("Errore. Inserire esattamente due coordinate.")
                    continue
                else:
                    x, y = int(mossa[0]), int(mossa[1])

                # Verifica che le coordinate siano nell'intervallo corretto
                if not (1 <= x <= 3) or not (1 <= y <= 3):
                    print("Errore. Le coordinate devono essere comprese tra 1 e 3.")
                    continue

                # Altri controlli, ad esempio controlla(mossa)
                if controlla((x, y), mosse):
                    print("Errore. La mossa è già stata fatta.")
                    continue

                # Se tutto è a posto, aggiungi la mossa e visualizza lo stato del gioco
                mosse.append((x, y))

                # Se funzione gioco ritorna vera alla stoppa
                if gioco(mosse):
                    exit()
                break

            except ValueError:
                print("Errore. Inserire valori numerici per le coordinate.")

if __name__ == "__main__":
    main()