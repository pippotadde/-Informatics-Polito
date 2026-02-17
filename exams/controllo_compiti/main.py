def controllo(diz, posti):
    possibili = ['A', 'B', 'C', 'D']
    for fila, studenti in enumerate(posti):
        for colonna, studente in enumerate(studenti):
            for i in range(colonna-1, colonna+1):
                sospetto = posti[fila][i]
                if studente == sospetto:
                    continue
                elif diz[studente] == diz[sospetto]:
                    print(f"Le risposte di {studente} e {sospetto} sono le stesse.")
                else:
                        ok = True
                        numero = len(diz[studente])
                        for i in range(numero):
                            if (diz[studente][i] != diz[sospetto][i]) and (diz[studente][i] in possibili):
                                ok = False
                                break
                        if ok == True:
                            a = [x for x in diz[studente] if x != "-"]
                            b = [x for x in diz[sospetto] if x != "-"]
                            if len(a) < len(b):
                                print(f"{studente} può aver copiato da {sospetto}")
                            else:
                                print(f"{sospetto} può aver copiato da {studente}")
                    
def postazioni():
    posti = []
    try:
        with open("posizioni.txt", "r") as f:
            for line in f:
                line = line.strip().split()
                studenti = []
                for studente in line:
                    studenti.append(studente)
                posti.append(studenti)
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return posti

def crea_diz():
    diz = {}
    try:
        with open("risposte.txt", "r") as f:
            for line in f:
                line = line.strip().split()
                nome = line[0]
                risposte = line[1:]
                diz[nome] = risposte
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    posti = postazioni()
    controllo(diz, posti)

if __name__ == "__main__":
    main()