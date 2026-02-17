# Chiedi all'utente di inserire il denaro speso in prodotti alimentari
while True:
    try:
        spesa = float(input("Inserire denaro speso in prodotti alimentari: "))
        break
    except ValueError:
        print("Reinserire valore.")

# Calcola il bonus sconto in base alla spesa
if spesa >= 10 and spesa < 60:
    bonus = 8
    print("Sconto del 8%")
elif spesa >= 60 and spesa < 150:
    bonus = 10
    print("Sconto del 10%")
elif spesa >= 150 and spesa < 210:
    bonus = 12
    print("Sconto del 12%")
elif spesa >= 210:
    bonus = 14
    print("Sconto del 14%")
else:
    bonus = 1
    print("Nessuno sconto")

# Se sconto bonus uguale a 1, non c'è nessuno sconto
if bonus == 1:
    print("Valore finale: ", spesa)
else: # Calcola il valore finale con sconto
    sconto = spesa - (spesa * bonus / 100)
    print("Valore finale: ", sconto)
