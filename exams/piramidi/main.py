def stampa(mappa, cordinate):
    altezze = []
    print("Cime: (altezza, riga, colonna)")
    for cor in cordinate:
        y = cor[0]
        x = cor[1]
        print(f"{mappa[x][y]}, {y}, {x}")
        altezze.append(mappa[y][x])
    altezza = float(sum(altezze) / len(altezze))
    print(f"Altezza media: {round(altezza, 2)} m")

def trova_cime(mappa):
    cordinate_cime = []
    for y, linea in enumerate(mappa):
        for x, valore in enumerate(linea):
            ok = True
            for yc in range(y-1, y+1):
                if not ok:
                    break
                for xc in range(x-1, x+1):
                    if (y, x) == (yc, xc):
                        continue
                    elif valore == mappa[yc][xc] + 1:
                        ok = True
                    else: 
                        ok = False
                        break
            if ok:
                cordinata = (y, x)
                cordinate_cime.append(cordinata)
    return cordinate_cime


def crea_mappa():
    mappa = []
    try:
        with open("mappa.txt", "r") as f:
            for line in f:
                linea = []
                line = line.strip().split()
                for n in line:
                    n = int(n)
                    linea.append(n)
                mappa.append(linea)
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return mappa

def main():
    mappa = crea_mappa()
    cordinate = trova_cime(mappa)
    stampa(mappa, cordinate)

if __name__ == "__main__":
    main()