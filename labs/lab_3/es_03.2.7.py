# Libreria sulle conversioni, che si possono fare-
conversioni = {
    ('ml', 'fl'): 0.033814,
    ('l', 'oz'): 33.814,
    ('g', 'oz'): 0.035274,
    ('kg', 'lb'): 2.20462,
    ('mm', 'in'): 0.0393701,
    ('cm', 'in'): 0.393701,
    ('m', 'ft'): 3.28084,
    ('km', 'mi'): 0.621371,
}

while True:
    # Richiesta all'utente delle unità di misura e verifica se esiste
    while True:
        UNITA_1 = input("Inserisci l'unità di misura di partenza (ml, l, g, kg, mm, cm, m, km): ")
        if UNITA_1 == "ml" or "l" or "g" or "kg" or "mm" or "cm" or "m" or "km":
            break
        else:
            print("Rinserive unità.")
    # Richiesta all'utente delle unità di misura e verifica se esiste
    while True:
        UNITA_2 = input("Inserisci l'unità di misura verso la quale vuoi effettuare la conversione (fl, oz, gal, oz, lb, in, ft, mi): ")
        if UNITA_2 == "fl" or "oz" or "gal" or "lb" or "in" or "ft" or "mi":
            break
        else:
            print("Rinserive unità.")
    
    # Verifica se le unità di misura sono compatibili nella libreria 
    if (UNITA_1, UNITA_2) in conversioni:
        valore_1 = float(input(f"Inserisci in {UNITA_1}: ")) # Se si prendi in input valore
        valore_2 = valore_1 * conversioni[(UNITA_1, UNITA_2)] #Converti in base informazioni libraria
        print(valore_1, UNITA_1, " corrispondono a ", valore_2, UNITA_2) #stampa risultato conversione
        break #rompi ciclo
    else:
        print("Conversione non compatibile. Assicurati di inserire unità di misura compatibili.")