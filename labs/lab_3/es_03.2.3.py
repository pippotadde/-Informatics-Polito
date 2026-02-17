mese = int(input("Inserisci mese: "))  # Chiedi all'utente di inserire un mese
giorno = int(input("Inserisci giorno: "))  # Chiedi all'utente di inserire un giorno

if mese <= 3:  # Se il mese è tra gennaio e marzo
    if mese % 3 == 0 and giorno >= 21:  # Se il mese è divisibile per 3 e il giorno è maggiore o uguale a 21
        print("Spring")  # È primavera
    else:
        print("Winter")  # Altrimenti è inverno
elif mese <= 6:  # Se il mese è tra aprile e giugno
    if mese % 3 == 0 and giorno >= 21:  # Se il mese è divisibile per 3 e il giorno è maggiore o uguale a 21
        print("Summer")  # È estate
    else:
        print("Spring")  # Altrimenti è primavera
elif mese <= 9:  # Se il mese è tra luglio e settembre
    if mese % 3 == 0 and giorno >= 21:  # Se il mese è divisibile per 3 e il giorno è maggiore o uguale a 21
        print("Fall")  # È autunno
    else:
        print("Summer")  # Altrimenti è estate
elif mese <= 12:  # Se il mese è tra ottobre e dicembre
    if mese % 3 == 0 and giorno >= 21:  # Se il mese è divisibile per 3 e il giorno è maggiore o uguale a 21
        print("Winter")  # È inverno
    else:
        print("Fall")  # Altrimenti è autunno
