def zodiaco():
    diz = {}
    try:
        with open("zodiaco.csv", "r") as f:
            for line in f:
                line = line.strip("\n").split(",")
                if (len(line) != 3):
                    raise ValueError("Errore: troppi o pochi dati nel file")
                else:
                    zodiaco = line[0]
                    inizio = line[1].strip().split("/")
                    fine = line[2].strip().split("/")
                    inizio = (int(inizio[0][:2]), int(inizio[1][:2]))
                    fine = (int(fine[0][:2]), int(fine[1][:2]))
                    goal = 0 
                    diz[zodiaco] = [inizio, fine, goal]
    except OSError as e:
        print(f"Errore nel file  {e.filename}")
        exit()
    return diz

def assegna_punti(diz):
    try:
        with open("sportivi.csv", "r") as f:
            for line in f:
                line = line.strip("\n").split(",")
                if (len(line) != 4):
                        raise ValueError("Errore: troppi o pochi dati nel file")
                else: 
                    data = line[-1].strip().split("/")
                    giorno = int(data[0])
                    mese = int(data[1])
                    goal = int(line[1])         
                    for key, valore in diz.items():
                        inizio, fine = valore[0], valore[1]
                        if (inizio[1] <= mese <= fine[1]):
                            if (mese == inizio[1]):
                                if (giorno >= inizio[0] ):
                                    valore[2]  += goal 
                            if (mese == fine[1]):
                                if (giorno <= fine[0] ):
                                    valore[2]  += goal  
    except OSError as e:
        print(f"Errore nel file  {e.filename}")
        exit()
    return diz

def stampa(diz):
    mas = max(diz.items(), key=lambda valore: valore[1][2])
    for key, valore in diz.items():
        if valore[2] == mas[1][2]:
            print(f"{key} - ({valore[2]}", end="")
            print("*" * 50)
        else:
            if (mas[1][2] != 0):
                proporzione = int((valore[2] * 50) / mas[1][2])
                print(f"{key} - ({valore[2]})", end="") 
                print("*" * proporzione)
            else: 
                print("Errore nei punteggi.")

def main(): 
    diz = zodiaco()
    diz = assegna_punti(diz)
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][2], reverse =  True))
    stampa(diz)

if __name__ == "__main__":
    main()