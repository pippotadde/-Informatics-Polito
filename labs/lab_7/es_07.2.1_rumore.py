def rumore(lista):
    for i in range(len(lista)):                             # per i che va da 0 al numero di quanti elementi ci sono nella lsita
        if i == 0:                                              # qunado i è uguale a 0
            n = int((lista[i] + lista[i + 1]) / 2)                  # assegan a n il nunmero (la media tra in numero posizione i e il suo succesibo)
            lista.pop(0)                                            # elimina numero in posizione 0
            lista.insert(i, n)                                      # inserisce in posione i il numero n
        elif i == len(lista) - 1:                               # se i è l'umtimo nuero della lista
            n = int((lista[i - 1] + lista[i]) / 2)                  # assegana ad n la media tra l'ultimo numero e quello prima
            lista.pop(-1)                                           # elimina l'ultimo numero della lista
            lista.insert(i, n)                                      # inserisce in ultima posizione della lista il numero n
        else:
            n = int((lista[i - 1] + lista[i] + lista[i + 1]) / 3)   # assegna ad n la media tra numero posione i con quello prima e dopo
            lista.pop(i)                                            # elimina numero IN POSIZIONE I della lista
            lista.insert(i, n)                                      # inserisce in posione i il numero n
    
    print(f"lista ora:  {lista}")   # stampa lista aggiornata

def main():
    # lista
    lista = []

    # adesso anche no, dio bon è sempre uguale    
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

    print(f"lista prima:  {lista}") # stampa lista prima

    rumore(lista) # manado alla funzione rumosre la lista

if __name__ == "__main__":
    main()
    