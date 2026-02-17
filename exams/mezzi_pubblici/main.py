def stampa(nomi, diz_fermate, diz_autisti):
    print()
    chiave =  max(diz_fermate, key=lambda valore: diz_fermate[valore][1])
    print(f"La fermata in cui salgono più passeggeri ({diz_fermate[chiave][1]}) è {nomi[chiave]}")
    print()
    chiave =  max(diz_fermate, key=lambda valore: diz_fermate[valore][2])
    print(f"La fermata in cui scendono più passeggeri ({diz_fermate[chiave][2]}) è {nomi[chiave]}")
    print()
    diz_autisti =  dict(sorted(diz_autisti.items(), key=lambda valore: valore, reverse=True))
    print("Lista di autisti ordinata in base al numero di passeggeri:")
    for ch, valore in diz_autisti.items():
        print(f"{nomi[ch]} con {valore} passsegeri")

def diz_nomi():
    diz = {}
    try:
        with open("database.txt", "r") as f:
            for line in f:
                line = line.strip().split(":")
                diz[line[0]] = line[1]
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz

def crea_diz():
    diz_fermate = {}
    diz_autisti = {}
    try:
        with open("dati_aeroporto_torino.csv", "r") as f:
            infomazioni = f.readline().strip().split(",")
            fermate = infomazioni[2:]
            for fermata in fermate:
                diz_fermate[fermata] = [0, 0 ,0]
            for line in f:
                line = line.strip().split(",")
                id = line[0]
                passegeri = line[2:]
                count = 0
                chiavi = list(diz_fermate.keys())
                for numero in passegeri:
                    if numero == "--":
                        continue
                    elif numero.startswith("-"):
                        n = int(numero[1:])
                        diz_fermate[chiavi[count]][0] -= n
                        diz_fermate[chiavi[count]][2] += n

                    elif "/" in numero:
                        numero = numero.split("/")
                        n = int(numero[0])
                        diz_fermate[chiavi[count]][0] += n
                        diz_fermate[chiavi[count]][1] += n
                        if id in diz_autisti:
                            diz_autisti[id] += n
                        else:
                            diz_autisti[id] = n
                        n = int(numero[1])
                        diz_fermate[chiavi[count]][0] -= n
                        diz_fermate[chiavi[count]][2] += n
                    else:
                        n = int(numero)
                        diz_fermate[chiavi[count]][0] += n
                        diz_fermate[chiavi[count]][1] += n
                        if id in diz_autisti:
                            diz_autisti[id] += n
                        else:
                            diz_autisti[id] = n
                    count += 1
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz_fermate, diz_autisti

def main():
    diz_fermate, diz_autisti = crea_diz()
    nomi = diz_nomi()
    stampa(nomi, diz_fermate, diz_autisti)

if __name__ == "__main__":
    main()