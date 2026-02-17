# numeri inseriti, esclusi il minimo e il massimo 
def es1(valori):
    copia = valori.copy() # crea una copia della lista valori
    copia.remove(min(valori))   # rimuvi in copia il valore minimo di valori
    copia.remove(max(valori))   # rimuovi in copia il valore massimo di valori
    stringa = ":".join(map(str, copia)) # assegna a stringa. 
    print(stringa) # stampa stringa
# i soli numeri pari
def es2(valori):
    copia = valori.copy()   # crea copia
    rimuovere = []  # creao lista
    for i in copia: # per ogni elemento innella lista copia
        if i % 2 == 1:  # se è dipari, lo aggiungo alla lista rimuovere
            rimuovere.append(i)
    
    for i in rimuovere: # per ogni elemento di rimuovere
        copia.remove(i) # rimuovi elemento da lista copia
    stringa = ":".join(map(str, copia))
    print(stringa)

#  i soli numeri di 2 cifre
def es3(valori):
    copia = valori.copy() # crea copia
    rimuovere = []  # lista elementi da rimuovere
    for i in copia: # per ogni elemento in lista maggiora di 9
        if i < 9:
            rimuovere.append(i)     # aggiungi a lista rimuovere
    for i in rimuovere: # rimuovo elementi
        copia.remove(i)
    stringa = ":".join(map(str, copia))
    print(stringa)

def main():
    while True:
        #input 
        lista = input("Inserisci una serie di valori separati da ':' (es. 1:2:3): ") # presa in put una stringa 
        valori = []    # lista 

        try: # prova 
            for i in lista.split(":"): # i assume in lista. lista.split() sepera la stringa in ogni :
                valore = int(i) # trasforma il valore in numero
                
                # Verifica che il valore sia positivo
                if valore > 0:
                    valori.append(valore) # e lo aggiunge alla lista
        except ValueError:                                                     # se non riesce a fare ciò e da errore allora 
            print("Errore: Inserire solo numeri interi positivi separati da ':'.")
        
        # se lista valori ha almeno 2 elementi rompi i ciclo, se no ripeti.
        if len(valori) > 1: 
            break
        else:
            print("Errore")

    print("Valori inseriti:", valori) # print

    # funzioni, dove mando in input lista valori
    es1(valori)
    es2(valori)
    es3(valori)

if __name__ == "__main__":
    main()
