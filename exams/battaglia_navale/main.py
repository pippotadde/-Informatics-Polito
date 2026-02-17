import os
G1 = 1
G2 = 2

def stampa_matrice(mosse_giocate, navi):
    lettere = list("ABCDEFGHIJ")
    print("  | 1| 2| 3| 4| 5| 6| 7| 8| 9|10|")
    for y, lettera in enumerate(lettere):
        print(f"{lettera} |", end="")
        for x in range(10):
            if (y, x) in mosse_giocate and (y, x) in navi:
                print(" x |", end="")
            elif (y, x) in mosse_giocate:
                print(" o |", end="")
            else:
                print("   |", end="")
        print("\n--" + "---" * 15)
    print()

def controllo(g, mossa, navi, mosse_giocate):
    print(f"E' il turno del giocatore {g}")
    if mossa in navi:
        print("Colpito")
        stampa_matrice(mosse_giocate ,navi)
    else:
        print("Acqua")
        stampa_matrice(mosse_giocate ,navi)
    if sorted(navi) == sorted(mosse_giocate):
        print(f"Giocatore {g} ha vinto.")
        exit()
    
def gioco(navi1, navi2, mosse):
    mosse1 = []
    mosse2 = []
    count = 3
    for mossa in mosse:
        if count % 2 == 0:
            mosse1.append(mossa)
            controllo(G2, mossa, navi2, mosse1) 
        elif count % 2 == 1:
            mosse2.append(mossa)
            controllo(G1, mossa, navi1, mosse2)
        count += 1
    print("Mosse finite, nussun vincitore.")
    print()

def read_mosse():
    mosse = []
    lettere = list("ABCDEFGHIJ")
    try:
        with open("mosse.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                if len(line) == 2:
                    for y, i in enumerate(lettere):
                        if i == line[0]:
                            line[0] = y + 1
                    mossa = (line[0], int(line[1]))
                    mosse.append(mossa)      
                else:
                    print(f"Errore quatitta dati nel file {f.name}")
    except (OSError, ValueError) as e:
        if isinstance(e, OSError):
            raise(f"Errore nel file {e.filename}.")
        if isinstance(e, ValueError):
            raise(f"Erore conversione dei dati.")
    return mosse

def read_file(file):
    lista = []
    try:
        with open(file, "r") as f:
            for y, line in enumerate(f):
                y = y + 1
                line = line.strip()
                for x, valore in enumerate(line):
                    x = x + 1
                    if valore == "1" or valore == "2":
                        coordinata = (y, x)
                        lista.append(coordinata)
    except (OSError) as e:
        raise(f"Errore nel file {e.filename}.")
    return lista

def read_input():
    ok = True
    while ok == True:
        print("Giocatre 1:")
        file1 = input("Inserire nome del file: ")
        if os.path.isfile(file1):
            ok = False
        else:
            print(f"Il file {file1} non esiste.")
    ok = True
    while ok == True:
        print("Giocatre 2:")
        file2 = input("Inserire nome del file: ")
        if os.path.isfile(file2):
            ok = False
        else:
            print(f"Il file {file2} non esiste.")
    return file1, file2

def main():
    file1, file2 = read_input()
    navi1 = read_file(file1)
    navi2 = read_file(file2)
    mosse = read_mosse()
    gioco(navi1, navi2, mosse)
    stampa_matrice(navi1, navi2, mosse)

if __name__ == "__main__":
    main()