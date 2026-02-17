biglietti = 100
mas = 4

while biglietti > 0:
    while True:
        if biglietti <= mas:
            mas = biglietti
        n = int(input("Quanti biletti vuoi acquistare (max = 4)?  "))
        if n <= mas:
            break
        else: 
            print("Inserire numero disponibile di biglietti.")
    biglietti = biglietti - n
    print("Biglietti rimasti ", biglietti)