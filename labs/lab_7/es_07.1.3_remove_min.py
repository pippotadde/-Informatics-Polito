def main():
    # creazione liste
    v = []
    lista = []

    while True:
        input_valore = input("Inserire valore: ")       # inserirer input 
        if input_valore == " ":                             # se input è vuoto
            break                                               # rompi ciclo
        try:
            n = int(input_valore)                       # prova e trasforma input in numero
            if n > 0:                                       # se n positivo
                v.append(n)                                     # aggiungi n a lista v
        except ValueError:                              # se la prova da errore
            print("Inserire un valore valido.")

    lista = remove_min(v)                               # lista uagle risultato funzione remove_min
    print(f"Lista iniziale:  {v}")
    print(f"Lista senza il valore minimo: {lista}")

# funzione
def remove_min(v):      
    if not v:                       # se lista è vuota
        print("La lista è vuota. ")     
        exit()                          #esci

    # varabile per tenere traccia posizione
    index = 0   

    for i in range(1, len(v)):          # per i che va da 1 a qunanti elenti in v
        if v[i] < v[index]:                 # se numero in v alla posione i è minore di quello in posizione index
            index = i                           # allora index divanta i
    return v[:index] + v[index + 1:]    # ritorna a main tutti i numeri della lista prima e dopo il numero in posiiozne index

if __name__ == "__main__":
    main()
