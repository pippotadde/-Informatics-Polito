D = 2

def trova_massimi(mappa):
    massimi = []
    righe = len(mappa)
    colonne = len(mappa[0])
    for indicey in range(D, righe - D):
        for indicex in range(D, colonne - D):
            valore = int(mappa[indicey][indicex])
            massimo = True      
            for dy in range(-D, D + 1):
                for dx in range(-D, D + 1):
                    if dy == 0 and dx == 0:
                        continue
                    if int(mappa[indicey + dy][indicex + dx]) >= valore:
                        massimo = False
                        break
                if not massimo:
                    break
            if massimo:
                massimi.append((indicey, indicex))
    return massimi

def stampa(mappa, massimi):
    print()
    for y, linea in enumerate(mappa):   
        for x, valore in enumerate(linea):
            punto = (y, x)
            if punto in massimi:
                print(f"{valore} ", end="")
            else:
                print(" - ", end="")
        print()

def crea_mappa():
    mappa = []
    try:
        with open("mappa.txt", "r") as f:
            for line in f:
                linea = []
                line = line.strip().split(" ")
                for i in line:
                    linea.append(i)
                mappa.append(linea)
                
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}")
    return mappa

def main():
    mappa = crea_mappa()
    massimi = trova_massimi(mappa)
    stampa(mappa, massimi)

if __name__ == "__main__":
    main()