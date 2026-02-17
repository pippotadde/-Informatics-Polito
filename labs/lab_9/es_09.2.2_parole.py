def gioco(parola1, parole, turno):
    turno += 1
    parole.append(parola1)
    parola1.lstrip()
    f = parola1[-2:]
    if turno % 2 == 0:
        giocatore = "Giocatore 2"
    else:
        giocatore = "Giocatore 1"
    parola2 = input(f"Prossima parola, tocca a {giocatore}, turno {turno}: ")
    if parola2.startswith(f) and parola2 not in parole:
        parole.append(parola2)
        print("Giusto.")
        gioco(parola2, parole, turno)
    elif parola2 in parole:
        print("La parola è già stata detta.")
        if giocatore == "Giocatore 1":
            print("vince Giocatore 2")
        else:
            print("vince Giocatore 1")
        print("fine.")
        exit()
    elif not parola2.startswith(f):
        print("La parola non inzia correttamente.")
        if giocatore == "Giocatore 1":
            print("vince Giocatore 2")
        else:
            print("vince Giocatore 1")
        print("fine.")
        exit()     

def main():
    parole = []
    turno = 1
    print()
    print(" - Gioco delle parole -")
    print("regole: inseririe la parola che iniza con le ultima 2 lettere della parola prencedetne.")
    print("Il gioco termina se uno giocatora sbaglia o se una parola viene ripetuta. ")
    print("Inserisci un asterisco (*) per abbandonare la partita.")
    print()
    parola1 =  input("Prima parola, Giocatore 1: ")

    gioco(parola1, parole, turno)

if __name__ == "__main__":
    main()