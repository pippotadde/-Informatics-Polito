def stampa_video(diz):
    print("Risultati:")
    for key, valore in diz.items():
        print(f"{key} con punteggio di {valore[0]}")
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][1], reverse = True))
    for key, valore in diz.items():
        if valore[1] != 0:
            print(f"{key} ha abbattuto tutti i birilli {valore[1]} volte")
        if valore[2] != 0:
            print(f"{key} non ha abbattuto nessun birillo {valore[2]} volte")

def crea_diz():
    diz = {}
    try:
        with open("bowling.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(";")
                user = line[0] + " " + line[1]
                strike = 0
                punti = 0
                nulli = 0
                for i in line[2:]:
                    tiro = int(i)
                    punti += tiro
                    if tiro == 10:
                        strike += 1
                    elif tiro == 0:
                        nulli += 1
                diz[user] = [punti, strike, nulli]
    except OSError as e:
        raise (f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1], reverse = True))
    stampa_video(diz)

if __name__ == "__main__":
    main()