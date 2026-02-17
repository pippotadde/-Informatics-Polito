def es(lista):
    for i in lista:           # i assume ogni elemneto in lista 
        if i == max(lista):     # se l'lemto è il maggiore stampa 40 aasteristi
            print("*" * 40)     
        else:                   # altrimenti assegna x la porpozione su 40 e il valore massimo con valore del numeor
            x = round((40 * i) / max(lista)) 
            print("*" * x)      # stampa asterichi

def main():
    lista = []
    # ciclo presa input valori
    while True:
        a = input("Interrompere con spazio. Inserire valore: ")
        if a == " ":
            break
        try:
            a = int(a)
            if a >= 0:
                lista.append(a)
        except ValueError:
            print("Inserire un valore valido.")
    # funzione 
    es(lista)

if __name__ == "__main__":
    main()