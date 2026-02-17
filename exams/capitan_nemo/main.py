def stampa(viaggi, durata_tot_viaggi, numero_passegeri, diz_pietre, top_3):
    print()
    try:
        print(f"Durata media dei viaggi: {round((durata_tot_viaggi / float(len(viaggi))), 1)}")
    except ZeroDivisionError:
        raise ZeroDivisionError("Errore: divisione per 0")
    print()
    print(f"Numero totale di passeggeri: {numero_passegeri}")
    print()
    for luogo, pietre in diz_pietre.items():
        pietre = str(pietre)
        pietre = pietre.replace("[", "")
        pietre = pietre.replace("]", "")
        pietre = pietre.replace("'", "")
        pietre = pietre.replace('"', "")
        print(f"{luogo}: {pietre}")
    print()
    print(f"I tre tipi di pietre preziose più comuni: {top_3[0]}, {top_3[1]}, {top_3[2]}")
    print()

def cerca_pietre_preziose(pietre):
    top_3 = []
    diz_pietre = {}
    for luogo, pietre in pietre.items():
        for pietra in pietre:
            if pietra in diz_pietre:
                diz_pietre[pietra] += 1
            else:
                diz_pietre[pietra] = 1
    diz_pietre = dict(sorted(diz_pietre.items(), key=lambda valore: valore, reverse=True))
    count = 0
    for pietra, numero in diz_pietre.items():
        top_3.append(pietra)
        count += 1
        if count == 3:
            break
    return top_3

def crea_pietre():
    diz = {}
    try:
        with open("pietre_preziose_luoghi.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                diz[line[0]] = line[1:]
    except (OSError, ValueError) as e:
        if isinstance(e, OSError):
            raise(f"Errore nel file {e.filename}.")
        if isinstance(e, ValueError):
            raise(f"Erore conversione dei dati.")
    return diz
                       
def crea_viaggi():
    diz = {}
    durata_tot_viaggi = 0
    numero_passegeri = 0
    try:
        with open("viaggi_nemo.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                if len(line) == 3:
                    diz[line[0]] = [int(line[1]), int(line[2])]
                    durata_tot_viaggi += int(line[1])
                    numero_passegeri += int(line[2])
                else:
                    print(f"Errore: numeor dati nel file {f.name}")
                    exit()
    except (OSError, ValueError) as e:
        if isinstance(e, OSError):
            raise(f"Errore nel file {e.filename}.")
        if isinstance(e, ValueError):
            raise(f"Erore conversione dei dati.")
    return diz, durata_tot_viaggi, numero_passegeri

def main():
    viaggi, durata_tot_viaggi, numero_passegeri =  crea_viaggi()
    pietre = crea_pietre()
    top_3 = cerca_pietre_preziose(pietre)
    stampa(viaggi, durata_tot_viaggi, numero_passegeri, pietre, top_3)

if __name__ == "__main__":
    main()