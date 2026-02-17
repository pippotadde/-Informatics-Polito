def massimi_locali(lista):
    massimi = []

    for i in range(0, len(lista)):                      # i passa da 0 al numero di quanti elementi ci sono nella lista
        if lista[i - 1] < lista[i] > lista[i + 1]:          # cotrolla se il numero auttale posizione i e maggiore del numero nella posizione prima e dopo
            massimi.append(i + 1)                                   # se si aggiungi alla lista massimi

    if not massimi:                                     # se la lista masssimi è vuota
        print("Non ci sono massimi locali.")
    else:                                               # altrimenti stampa lista
        print(f"Posizione dei masssimi locali: {massimi}") 


def main():
    lista = []

    # presa input sempre solita storia bro
    while True:
        input_valore = input("Inserire valore: ")
        if input_valore == " ":
            break
        try:
            n = int(input_valore)
            if n > 0:
                lista.append(n)
        except ValueError:
            print("Inserire un valore valido.")

    # chiamo la funzione massimi_locali, mandandoli la lista dei numeri
    massimi_locali(lista)

if __name__ == "__main__":
    main()