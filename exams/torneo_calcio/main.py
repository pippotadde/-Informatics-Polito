def risultati(diz):
    print()
    diz = dict(sorted(diz.items(), key=lambda valore: (valore[1][0], valore[1][1]-valore[1][2]),  reverse = True))
    print("Classifica: ")
    count = 0
    for chiave, valore in diz.items():
        count += 1
        print("{}° {:<10} - Punti: {:<10} - Goal fatti: {:<10} - Goal subiti {:<10}".format(count, chiave, valore[0], valore[1], valore[2]))
    top_a = max(diz, key=lambda valore: diz[valore][1])
    top_d = min(diz, key=lambda valore: diz[valore][2])
    print()
    print(f"Miglior attacco: {top_a} - Gol fatti: {diz[top_a][1]}")
    print(f"Miglior difesa: {top_d} - Gol subiti: {diz[top_d][2]}")
    print()

def crea_diz():
    diz = {}
    try:
        with open("torneo.txt", "r") as  f:
            for line in f:
                line = line.strip().split(":")
                if len(line) == 4:
                    sq1 = line[0]
                    sq2 = line[1]
                    gol1 = int(line[2])
                    gol2 = int(line[3])

                    if gol1 > gol2:
                        p1 = 3
                        p2 = 1
                    elif gol1 < gol2: 
                        p1 = 1
                        p2 = 3
                    else: 
                        p1 = p2 =2

                    if sq1 in diz:
                        diz[sq1][0] += p1
                        diz[sq1][1] += gol1
                        diz[sq1][2] += gol2
                    else:
                        diz[sq1] = [p1, gol1, gol2]
                    
                    if sq2 in diz:
                        diz[sq2][0] += p2
                        diz[sq2][1] += gol2
                        diz[sq2][2] += gol1
                    else:
                        diz[sq2] = [p2, gol2, gol1]
                else:
                    print(f"Erroe nel file {f.name}")
    except (OSError, ValueError) as e:
        if isinstance(e, OSError):
            raise OSError(f"Errore nel file {e.filename}")
        elif isinstance(e, ValueError):
            raise OSError("Errore conversione dati")
    return diz


def main():
    diz = crea_diz()
    risultati(diz)

if __name__ == "__main__":
    main()