def visualizza(diz, line):
    giorno = int(line[1])
    for chiave, valore in diz.items():
        if valore[0] == giorno:
            print(f"giorno {valore[0]} ore {valore[1]}: {valore[2]}")

def inserisci(diz, line):
    giorno = int(line[1])
    ora = int(line[2])
    descrizione = " ".join(line[3:])
    appuntamento = len(diz) 
    for chiave, valore in diz.items():
        if valore[0] == giorno and valore[1] == ora:
            print(f"Impossibile inserire appuntamento - {descrizione}.")
            return diz
    diz[appuntamento] = (giorno, ora, descrizione)
    print("Appuntamento inserito correttamente. ")
    diz_calendario = dict(sorted(diz.items(), key=lambda item: (item[1][0], item[1][1])))
    return diz

def esegui_comandi(diz):
    try:
        with open("comandi.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(" ")
                if line[0] == "i":
                    diz = inserisci(diz, line)
                elif line[0] == "v":
                    visualizza(diz, line)
                else:
                    print(f"Errore, comando {line[0]} non riconosciuto")
                    exit()
    except OSError as e:
        print(f"Errore nel file {e.filename}")
        exit()
    return diz  

def crea_calendario():
    diz = {}
    appuntamento = 0
    try:
        with open("agenda.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(";")
                if len(line) != 3:
                    print("Errore troppi dati.")
                    exit()
                else:
                    giorno = int(line[0])
                    if not (0<= giorno <= 365):
                        print(f"Errore giorno in appuntamento {appuntamento}")
                        exit()
                    ora = int(line[1])
                    if not (0<= ora <= 23):
                        print(f"Errore ora in appuntamento {appuntamento}")
                        exit()
                    descrizione = line[2]
                    diz[appuntamento] = (giorno, ora, descrizione)
                    appuntamento += 1
    except OSError as e:
        print(f"Errore nel file {e.filename}")
    return diz

def main():
    diz_calendario = crea_calendario()
    diz_calendario = dict(sorted(diz_calendario.items(), key=lambda item: (item[1][0], item[1][1])))
    diz_calendario = esegui_comandi(diz_calendario)

if __name__ == "__main__":
    main()