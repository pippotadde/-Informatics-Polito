def es(lista_a, lista_b):
    for i, value in enumerate(lista_b): # i vienie itienarato e anche velue viene itinerato in i. assumendo i valori della lista_
        if value == max(lista_b): # se value è il valore massimo della lista
            print(f"{lista_a[i]}: {'*' * 40}")  # stampa 40 *
        else:   # altrimenti
            x = round((40 * abs(value)) / max(lista_b)) # porporzione (x sta a X come max sta a 40) arrotondando
            print(f"{lista_a[i]}: {'*' * x}")   # stampa * quanti x

def main():
    # liste
    lista_a = []
    lista_b = []
    while True:
        v = input("Interrompere con spazio. Inserire valore: ").split() #serie input divisi da " "
        if not v or v[0] == " ": # se input o il primo carattere è " " 
            break   # esci
        try:   # prova
            a = str(v[0]) # traforma il primo carattere in una stringa
            b = int(v[1]) # trasforma il secondo carattre in un numero
            # aggiunge elementi alla liste
            lista_a.append(a)   
            lista_b.append(b)
        except (ValueError, IndexError):    # se da Errore allora riprova(ciclo)
            print("Inserire un valore valido.")

    es(lista_a, lista_b)    # mande liste a funzione

if __name__ == "__main__":
    main()
