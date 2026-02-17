def discount(prices, is_pet):
    if is_pet:
        sconto = (prices * 20) / 100
        prices = prices - sconto
    return prices

def main():
    prices = 0
    is_pet = False
    spesa = []
    count = 0

    while True:
        put1 = input("Inserire (quit) per uscire, altrimenti inserire (y) se animale, (n) se non lo è: ")
        
        if put1.lower() == "quit":
            break

        while put1.lower() not in ["y", "n"]:
            print("Inserire un valore valido. Riprova.")
            put1 = input("Inserire (y) se animale, (n) se non lo è: ")

        put2 = 0
        while True:
            try:
                put2 = int(input("Inserire prezzo: "))
                if put2 >= 0:
                    break
                else:
                    print("Inserire un prezzo positivo.")
            except ValueError:
                print("Riprova.")

        spesa.append([put1, put2])
        print("Prodotto aggiunto correttamente.")

    if not spesa:
        exit()

    for prodotto in spesa:
        if prodotto[0].lower() == "y":
            is_pet = True
        else:
            count += 1
            prices += prodotto[1]

    if count > 0:
        print(f"Il totale con sconto è {discount(prices, is_pet)}.")
    else:
        print(f"Il totale è {prices}.")

if __name__ == "__main__":
    main()
