def stampa(sopravvissuti, yes, morti):
    percentuale  = float((yes * 100) / len(sopravvissuti))
    print(f"Sopravvissuti: {round(percentuale, 2)}%")
    print("Recupero salme esploratori")
    for morto in morti:
        print(f"{morto}: ({sopravvissuti[morto][0][0]}, {sopravvissuti[morto][0][1]})")


def  sopravvivenza(sopravvissuti, sopr, luoghi):
    ok = True
    luoghi_c = list(luoghi)
    while ok == True:
        if (sopravvissuti[sopr][0][0] - sopravvissuti[sopr][1] <= 0 or 
            sopravvissuti[sopr][0][0] + sopravvissuti[sopr][1] >= 500 or 
            sopravvissuti[sopr][0][1] - sopravvissuti[sopr][1] <= 0 or 
            sopravvissuti[sopr][0][1] + sopravvissuti[sopr][1] >= 500): 
            return True
        else:
            for coordinata in luoghi:
                if((sopravvissuti[sopr][0][0] - sopravvissuti[sopr][1] < coordinata[0]) or (sopravvissuti[sopr][0][0] + sopravvissuti[sopr][1] < coordinata[0])) and ((sopravvissuti[sopr][0][1] - sopravvissuti[sopr][1] < coordinata[1]) or (sopravvissuti[sopr][0][1] + sopravvissuti[sopr][1] < coordinata[1])):
                    sopravvissuti[sopr][0] = coordinata
                    luoghi.remove(coordinata)
                else:
                    return False
        
def crea_sopravvissuti():
    sopravvissuti = {}
    try:
        with open("survivors.txt", "r") as f:
            f.readline()
            for line in f:
                line = line.strip().split(",")
                if len(line) == 5:
                    coordinata = float(line[1]), float(line[2])
                    percorenza = float(line[3]) * float(line[4])
                    sopravvissuti[line[0]] = [coordinata, percorenza]
                else:
                    print(f"Errore nel file {f.name}")
    except (OSError, ValueError) as e:
        if isinstance (e, OSError):
            raise OSError(f"Errore nel file  {e.filename}")
        elif isinstance (e, ValueError):
            raise ValueError(f"Errorre conversione")
    return sopravvissuti

def crea_luoghi():
    luoghi = []
    try:
        with open("desert.csv", "r") as f:
            f.readline()
            for line in f:
                line = line.strip().split(",")
                if len(line) == 3:
                    if line[2] == "oasis":
                        coordinata = float(line[0]), float(line[1])
                        luoghi.append(coordinata)
                    else:
                        continue
                else:
                    print(f"Errore nel file {f.name}")
    except (OSError, ValueError) as e:
        if isinstance (e, OSError):
            raise OSError(f"Errore nel file  {e.filename}")
        elif isinstance (e, ValueError):
            raise ValueError(f"Errorre conversione")
    return luoghi

def main():
    morti = []
    yes = 0
    luoghi = crea_luoghi()
    sopravvissuti = crea_sopravvissuti()
    copia_sopravvissuti = dict(sopravvissuti)
    for sopravvissuto in copia_sopravvissuti:
        if sopravvivenza(sopravvissuti, sopravvissuto, luoghi):
            yes += 1
        else:
            morti.append(sopravvissuto)
    stampa(sopravvissuti, yes, morti)

if __name__ == "__main__":
    main()