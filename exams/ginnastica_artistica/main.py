def stampa_naz_vincente(diz):
    diz_win = {}
    for key, valore in diz.items():
        naz = valore[1]
        punti = valore[2]
        if naz in diz_win:
            diz_win[naz] += punti
        else: 
            diz_win[naz] = punti
    count = 1
    diz_win = dict(sorted(diz_win.items(), key = lambda valore: valore[1], reverse = True))
    print("Classifica complessiva nazioni:")
    for key, valore in diz_win.items():
        punti = round(valore, 1)
        print(f"{count}°) {key} - punteggio totale: {punti}")
        count += 1

def stampa_vincitrice(diz):
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][2], reverse = True))
    for key, valore in diz.items():
        if valore[0] == "F":
            print("Vincitrice femminile:")
            print(f"{key}, {valore[0]} - punteggio. {valore[2]}")
            return diz

def calcoli_punti(punteggi):
    punti = []
    for p in punteggi:
        p = float(p)
        punti.append(p)
    punti.remove(max(punti))
    punti.remove(min(punti))
    punteggio  = sum(punti)
    return punteggio

def crea_diz():
    diz = {}
    try:
        with open("punteggi.txt", "r") as f: 
            for line in f:
                line = line.strip().split(" ")
                nome_congnome = line[0] + " " + line[1]
                sesso = line[2]
                if (line[2] != "M") and (line[2] != "F"):
                    print(f"Errore dati nel {f}")
                    exit()
                else:
                    sesso = line[2]
                if len(line[3]) != 3:
                    print(f"Errore dati nel {f}")
                    exit()
                else: 
                    naz = line[3]
                if len(line[4:]) != 5:
                    print(f"Errore dati nel {f}")
                    exit()
                else: 
                    punteggio = calcoli_punti(line[4:])
                diz[nome_congnome] = [sesso, naz, punteggio]
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    diz = stampa_vincitrice(diz)
    stampa_naz_vincente(diz)

if __name__ == "__main__":
    main()