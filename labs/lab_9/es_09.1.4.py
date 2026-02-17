# crea input richiesto
def es(lista):
    for i in lista: # in ordine per ogni elemento della lista
        if i == max(lista): # se è l'elemenot maggiora
            print("*" * 40)     # allora stampa 40 *
        else:   # per tutti gli altir
            x = round((40 * abs(i)) / max(lista))   # assegna a x la porpozione per in base che il massimo sta a 40
            print("*" * x) # stampa gli asterischi in base a x

def main():
    lista = []
    # input
    while True:
        a = input("Interrompere con spazio. Inserire valore: ")
        if a == " ":
            break
        try:
            a = int(a)
            if int(a):
                lista.append(a)
        except ValueError:
            print("Inserire un valore valido.")

    # funzione
    es(lista)

if __name__ == "__main__":
    main()