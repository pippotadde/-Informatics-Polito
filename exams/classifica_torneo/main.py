def printa(diz):
    print("{:>50}".format("- CLASSIFICA - "))
    print("{:<20} | {:<10} | {:<10} | {:<10} | {:<10} | {:<10}".format("Squadra", "Giocate", "Punti", "Q", "PF", "PS"))
    print("-"*80)
    for chaive, valore in diz.items():
        print("{:<20} | {:<10} | {:<10} | {:<10} | {:<10} | {:<10}".format(chaive, valore[4], valore[0], valore[1], valore[2], valore[3]))

def sistema_diz(diz):
    for chiave, valore in diz.items():
        quoziente = float(valore[2] / valore[3])
        valore[1] = round(quoziente, 3)
    diz = dict(sorted(diz.items(), key=lambda valore: (valore[0], valore[1]), reverse= True))
    return diz

def crea_diz():
    diz = {}
    quoziente = 0
    giocate = 1
    try:
        with open("torneo.txt", "r") as f: 
            for line in f:
                line = line.strip().split(":")
                squadre = line[0].strip().split("-")
                punti = line[1].strip().split("-")
                squ1 = squadre[0].strip()
                squ2 = squadre[1].strip()
                pun1 = int(punti[0])
                pun2 = int(punti[1])
                if pun1 > pun2:
                    score1 = 3
                    score2 = 1
                elif pun1 < pun2:
                    score1 = 1
                    score2 = 3
                else:
                    score1 = score2 = 2
                if squ1 not in diz:
                    diz[squ1] = [score1, quoziente, pun1, pun2, giocate]
                else:
                    diz[squ1][0] += score1
                    diz[squ1][2] += pun1
                    diz[squ1][3] += pun2
                    diz[squ1][4] += 1
                if squ2 not in diz:
                    diz[squ2] = [score2, quoziente, pun2, pun1, giocate]
                else:
                    diz[squ2][0] += score2
                    diz[squ2][2] += pun2
                    diz[squ2][3] += pun1
                    diz[squ2][4] += 1
    except OSError as e:
        raise OSError (f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    diz = sistema_diz(diz)
    printa(diz)

if __name__ == "__main__":
    main()