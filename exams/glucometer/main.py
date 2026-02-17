def stampa_valori(diz):
    for key, valore in diz.items():
         print()
         for v in valore:
            if isinstance(v, (int)):
                pass
            else:
                b = v[0]
                c = v[1]
                print(f"{key} - alle {b} - {c}")

def ordina_diz(diz):
    for key, valore in diz.items():
        lunghezza = len(valore)
        diz[key].append(lunghezza)
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][-1], reverse = True))
    return diz

def crea_diz():
    diz = {}
    try:
        with open("glucometers.txt", "r") as f:
            for line in f:
                line = line.strip().split(" ")
                user = line[0]
                ora = line[1]
                glicemico = int(line[2])
                if glicemico < 200:
                    pass
                else: 
                    dato = (ora, glicemico)
                    if user in diz:
                        diz[user].append(dato)
                    else:
                        diz[user] = [dato]
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz    

def main():
    diz = crea_diz()
    diz = ordina_diz(diz)
    stampa_valori(diz)

if __name__ == "__main__":
    main()