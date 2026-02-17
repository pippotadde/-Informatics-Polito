#ciclo finchè valore non è valido
while True:
    try: # tnetativo output 
        valore = int(input("Inserisci un valore a 5 cifre: ")) #input
        if 10000 <= valore <= 99999:
            break  # Uscita dal ciclo se il valore è valido
        else:
            print("Il valore inserito non ha esattamente 5 cifre.")
    except ValueError: # accetta tentativo se valore non è valido (per ciclo)
        print("Inserisci un valore valido.")

valore_str = str(valore) # Conversione del valore numerico in una stringa

for cifra in valore_str: 
    print("Cifra:", cifra)

