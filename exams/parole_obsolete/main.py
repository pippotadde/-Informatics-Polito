def nuovo_testo(obsolete, testo):
    try:
        with open("nuovotesto.txt", "w") as f:
            for parola in testo:
                for key, sostituire in obsolete.items():
                    if parola == key:
                        parola = sostituire
                f.write(parola)
                f.write(" ")
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}") 
    return        

def stampa_video(numero_parole, obsolete, testo):
    print(f"Il numero di parole presenti nel testo è: {numero_parole}")
    print("Le parole obsolete sono così riportate nel testo originale:")
    for key in obsolete:
        numero = testo.count(key)
        print(f"{key}: {numero}")

def crea_testo():
    testo = []
    try:
        with open("testo.txt", "r") as f:
            for line in f:
                line = line.strip().split()
                for i in line:
                    testo.append(i)
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}") 
    return testo

def crea_diz():
    obsolete ={}
    try:
        with open("obsoleto.txt", "r") as f:
            for line in f:
                line = line.strip().split()
                obsolete[line[0]] = line[1]
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}")
    return obsolete

def main():
    obsolete = crea_diz()
    testo = crea_testo()
    numero_parole = len(testo)
    stampa_video(numero_parole, obsolete, testo)
    nuovo_testo(obsolete, testo)

if __name__ == "__main__":
    main()