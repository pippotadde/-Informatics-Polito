def confronto(lista, diz_frasi):
    print()
    detto  = []
    for parola in lista :
        for key, valore in diz_frasi.items():
            if (parola in valore) and (valore not in detto):
                if len(valore) < 50:
                    print(f"{valore}")
                else:
                    detto.append(valore)
                    stampa = valore[:50]
                    stampa = stampa + "..."
                    print(f"{stampa}")
    print() 

def crea_diz():
    diz = {}
    frase = ""
    count = 0
    ok = True
    try:
        with open("leggi_di_Murphy.txt", "r") as f:
            for line in f:
                line.strip()
                if ok == True:
                    frase = line.strip() + " - "
                else:
                    frase = frase.strip() + " " + line.strip()
                ok = False
                if line == "\n":
                    diz[count] = frase.lower()
                    frase = ""
                    count += 1
                    ok = True
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz

def argomenti():
    lista = []
    try:
        with open("argomenti.txt", "r") as f:
            for line in f:
                lista.append(line.strip())
    except OSError as e :
        raise OSError(f"Errore nel file {e.filename}")
    return lista

def main():
    lista = argomenti()
    diz_frasi = crea_diz()
    confronto(lista, diz_frasi)

if __name__ == "__main__":
    main()