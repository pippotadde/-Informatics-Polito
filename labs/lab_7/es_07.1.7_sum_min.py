def main():
    v = [] # lista

    while True:
        input_valore = input("Inserire valore: ") # input valorie
        if input_valore == " ":                     # se spazio 
            break                                       # rompi ciclo
        try:                                        # prova
            n = int(input_valore)                       # traforma input in numero
            if n > 0:
                v.append(n) 
        except ValueError:                          # se non riesci allora
            print("Inserire un valore valido.")

    sum_without_smallest(v)                         # Funzione

def sum_without_smallest(v):
    # varaibili
    somma = 0
    min_v = 0

    if not v:                           # se la lista è vuota 
        print("La lista è vuota.")
        return
    
    min_v = min(v)                  # min_v iìè il valore minimo della lista
    v.remove(min_v)                 # togli il valore minimo
    somma = sum(v)                  # somma tutti i numeri della lista v

    print(f"Somma senza il minimo ({min_v}): {somma}")  #print

if __name__ == "__main__":
    main()