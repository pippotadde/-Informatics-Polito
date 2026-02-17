def cinema():
    prezzi = [
        [10, 10, 10, 10, 10, 10, 10, 10, 10, 10],
        [10, 10, 10, 10, 10, 10, 10, 10, 10, 10],
        [10, 10, 10, 10, 10, 10, 10, 10, 10, 10],
        [10, 10, 20, 20, 20, 20, 20, 20, 10, 10],
        [10, 10, 20, 20, 20, 20, 20, 20, 10, 10],
        [10, 10, 20, 20, 20, 20, 20, 20, 10, 10],
        [20, 20, 30, 30, 40, 40, 30, 30, 20, 20],
        [20, 30, 30, 40, 50, 50, 40, 30, 30, 20],
        [30, 40, 50, 50, 50, 50, 50, 50, 40, 30]
    ]

    posti = {}

    for riga in range(len(prezzi)):
        for colonna in range(len(prezzi[riga])):
            chiave = f"{riga + 1}_{colonna + 1}"  # Aggiungere 1 per evitare zeri iniziali
            prezzo = prezzi[riga][colonna]
            stato_occupato = True  # Tutti i posti sono inizialmente liberi
            posti[chiave] = (prezzo, stato_occupato)
    
    return posti

def dispaly(posti):
    # Funzione per visualizzare la mappa dei posti
    for riga in range(1, 10):
        for colonna in range(1, 11):
            chiave = f"{riga}_{colonna}"
            prezzo, stato = posti[chiave]
            occupato = "X" if not stato else "O"
            print(f"{occupato} ", end="")
        print()

def es1(posti):
    dispaly(posti)
    while True:
        try:
            c = int(input("Inserire colonna (da 1 a 10): "))
            if 1 <= c <= 10:
                break
        except ValueError:
            print("Inserire numero valido. ")
    
    while True:
        try:
            r = int(input("Iinserire riga (da 1 a 9): "))
            if 1 <= r <= 9:
                break
        except ValueError:
            print("Inserire numero valido. ")

    s = [r, c]
    posto ="_".join(map(str, s))

    prezzo, stato = posti[posto]
    if stato:
        print(f"Il posto {posto} è libero.")
        posti[posto] = (prezzo, False)
        print(f"Il posto {posto} è stato prenotato.")
        dispaly(posti)
    else:
        print(f"Il posto {posto} è occupato.")
        print(f"Rispova.")
        print()
        es1(posti)

def es2(posti):
    while True:
        try:
            soldi = int(input("Inserire prezzo: "))
            if soldi > 0:
                break
            else:
                print("Tutti posti occupati. ")
        except ValueError:
            print("Inserire numero valido: ")
    
    disponibili = []

    for chiave, (prezzo, stato) in posti.items():
        if prezzo <= soldi and stato == True:
            disponibili.append(chiave)
    
    if disponibili:
        print(f"I posti con il prezzo {soldi} sono: {disponibili}")
        dispaly(posti)
        while True:
            p = input("Inserire posto come visualizzato per prenotore (es: 1_1): ")
            if p.lower() == "z":
                exit()
            elif p in disponibili and "_" in p:
                posti[p] = (prezzo, False)
                print(f"Il posto {p} è stato prenotato.")
                break
            else:
                print("Inserire posto valido o z per uscire. ")       
    else:
        print(f"Nessun posto trovato con il prezzo {soldi}.")
    dispaly(posti)


def main():

    posti = cinema()

    while True:
        print("*- - - MENU - - -")  
        print("Inserire 1 - per scegliere posto in base posizione.")
        print("Inserire 2 - per scegliere posto in base prezzo.")
        print("Inserire 3 - per uscire.")
        decisione = input("Decisione: ")
        if decisione == "1":
            es1(posti)
        elif decisione == "2":
            es2(posti)
        elif decisione == "3":
            exit()
        else:
            print("Inserire una risposta consentita. ")
            print()
        print()

if __name__ == "__main__":
    main()
