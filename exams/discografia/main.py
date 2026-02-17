def stampa(diz):
    anno = None
    for key, valore in diz.items():
        if valore[0] != anno:
            anno = valore[0]
            print(f"{anno}:")
        print(f"{key}- {valore[1]}")

def diz_canzoni(file, codice):
    diz = {}
    try:
        with open(file, "r") as f:
            for line in f:
               line = line.strip("\n").split(";")
               data = int(line[0])
               nome = line[1]
               diz[nome] = [data, codice]
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz

def crea_diz():
    diz_unito = {}
    try:
        with open("artisti.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(";")
                codice = line[0]
                file = line[1]
                diz_singolo = diz_canzoni(file, codice)
                diz_unito = diz_unito | diz_singolo
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz_unito

def main():
    diz = crea_diz()
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][0]))
    stampa(diz)
if __name__ == "__main__":
    main()