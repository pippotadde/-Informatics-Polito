def crea_schedine():
    diz = {}
    guadagno_lordo = 0
    try:
        with open("schedine.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(",")
                id = line[0]
                numeri= line[1:-1]
                prezzo = line[-1]
                if len(line) != 8:
                    print("Errore troppi dati in schedine.")
                    exit()
                elif len(numeri) != 6:
                    print(f"Errore troppi numeri nella schina {id}.")
                    exit()
                else:
                    diz[id] = numeri
                    guadagno_lordo += float(prezzo)
    except OSError as e:
        print(F"Errore nel file {e.filename}")
    return diz, guadagno_lordo

def numeri_vincenti():
    try:
        with open("vincente.txt", "r") as f:
            for line in f:
                numeri = line.strip("\n").split(" ")
            if len(numeri) != 6:
                print("Errore troppi numeri vincenti.")
                exit()
    except OSError as e:
        print(F"Errore nel file {e.filename}")
    return numeri

def n_premi():
    premi = []
    try:
        with open("premi.txt", "r") as f:
            for line in f:
                p = line.strip().split("	")
                if len(p) != 2:
                    print("Errore dati file premi.txt.")
                else:
                    premi.append(p)
    except OSError as e:
        print(F"Errore nel file {e.filename}")
    return premi

def game(diz, numeri_vincenti):
    vincitori = []
    for id, numeri in diz.items():
        conteggio = 0
        numeri_indovinati = []
        for n in numeri:
            if n == "*":
                conteggio += 1
                numeri_indovinati.append(n)
                continue
            else: 
                if n in numeri_vincenti:
                    conteggio += 1
                    numeri_indovinati.append(n)
        if conteggio >= 3:
            x = (id, numeri_indovinati)
            vincitori.append(x)
    return vincitori

def stampa_premi(vincitori, premi):
    spesa = 0
    for id in vincitori:
        n = len(id[1])
        for p in premi:
            tipo = int(p[0])
            if n == tipo:
                i = int(id[0])
                vittoria = int(p[1])
                numeri = id[1]
                spesa += vittoria
                numeri = id[1]
                print(f"ID_SCHEDINA: {i},  NUMERI_INDOVINATI: {numeri}  VINCITA: {vittoria}  TIPO PREMIO: {tipo}")
    return spesa

def calcoli(guadagno_lordo, spesa):
    guadagno = guadagno_lordo - spesa
    print()
    print(f"Guadagno netto degli organizzatori: {guadagno} euro")

def main():
    print()
    diz_schedine, guadagno_lordo = crea_schedine()
    numeri = numeri_vincenti()
    premi = n_premi()
    vincitori = game(diz_schedine, numeri)
    spesa = stampa_premi(vincitori, premi)
    calcoli(guadagno_lordo, spesa)
    exit()

if __name__ == "__main__":
    main()