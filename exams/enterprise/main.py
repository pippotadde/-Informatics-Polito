def stampa(passeggeri_tot, duarata, lingue,  top_3):
    print(f"Durata media dei viaggi:  {round(duarata, 1)}")
    print(f"Numero totale di passeggeri: {passeggeri_tot}")
    print("Lingue parlate su ciascun pianeta visitato:")
    for pianeta, lingue in lingue.items():
        print("{:<10} {}".format(pianeta, lingue))
    count = 0
    print(f"Tre lingue più ricorrenti tra i pianeti visitati: {top_3[0]}, {top_3[1]}, {top_3[2]}")
    

def trova_top(lingue):
    top_3 = []
    top_linge = {}
    for paineta, lingue in lingue.items():
        for lingua in lingue:
            if lingua in top_linge:
                top_linge[lingua] += 1
            else:
                top_linge[lingua] = 1 
    top_linge = dict(sorted(top_linge.items(), key=lambda valore: valore, reverse=True))
    count = 0
    for pineta, numero in top_linge.items():
        count += 1
        top_3.append(paineta)
        if count == 3:
            break
    return top_3

def crea_lingue():
    lingue = {}
    try:
        with open("lingue_pianeti.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                lingue[line[0]] = line[1:]
    except (OSError, ValueError, ZeroDivisionError) as e:
        if isinstance(e, OSError):
            raise OSError(f"Errore nel file{e.filename}")
        elif isinstance (e, ValueError):
            raise ValueError(f"Errore conversione file.")
    return lingue

def crea_diz():
    viaggi = []
    passeggeri_tot = 0
    duarata = 0
    try:
        with open("viaggi_enterprise.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                if len(line) == 3:
                    passeggeri_tot += int(line[2])
                    duarata += float(line[1])
                    viaggi.append(line[0])
                else:
                    print("Errore nel numeor di dati.")
                    exit()
            duarata = duarata / len(viaggi)
    except (OSError, ValueError, ZeroDivisionError) as e:
        if isinstance(e, OSError):
            raise OSError(f"Errore nel file{e.filename}")
        elif isinstance (e, ValueError):
            raise ValueError(f"Errore conversione file.")
        elif isinstance (e, ZeroDivisionError):
            raise ZeroDivisionError(f"Divisione per 0.")
    return passeggeri_tot, duarata

def main():
    passeggeri_tot, duarata = crea_diz()
    lingue = crea_lingue()
    top_3 = trova_top(lingue)
    stampa(passeggeri_tot, duarata, lingue, top_3)

if __name__ == "__main__":
    main()