# scambia tra loro il primo e l’ultimo elemento della lista
def es1(lista):
    lista[0], lista[-1] = lista[-1], lista[0]
    return(lista)   # ritona a main la lsita aggiornata.

# slitta tutti gli elemnti di una posizione
def es2(lista):
    lista.insert(0, lista.pop(-1))  # inserirsce in prima posizione l'ultimo elemneto e nel frattempo l'ho elimina 
    return(lista)

# Sostituire con 0 tutti gli elementi di valore pari.
def es3(lista):
    for i in range(len(lista)):         # ripete per tutti i valori nella lista
        if lista[i] % 2 == 0:                  # se numeor è pari (diviso per 2 da resto 0)
            lista[i] = 0                            # allora numeor uagule a 0
    return(lista) 

# Sostituire ciascun elemento, tranne il primo e l’ultimo, con il maggiore dei due elementi adesso adiacenti
def es4(lista):
    lista1 = lista.copy()               # creata una copia di lista che non puo essere modificata
    for i in range(1, len(lista1)-1):   # i passsera da 1 a qunati elementi ci sono nella lista -1
        if lista1[i-1] >= lista1[i+1]:      # per ogni numero guarda se quello prima è maggiore o ugulae a quello dopo 
            lista[i] = lista1[i-1]              # se si allora il numero è uaguale a quello prima 
        else:
            lista[i] = lista1[i+1]              # altrimenti il numero è uaguale a quello dopo 
    return(lista)

#Eliminare l’elemento centrale della lista se questa ha dimensione dispari, altrimenti eliminare i due elementi centrali. 
def es5(lista):
    n = len(lista)    # n uguale alla lunghezza della lista
    if n % 2 == 1:    # se la lista è dispari
        lista.pop(round(n/2))   # elimina elemneto posizione a meta
    else:
        n = (n/2)+1                # altrimneti aggiungi 1 alla meta
        lista.pop(round(n/2))      # elimina elenti in posizione in mezzo
        lista.pop(round(n/2)-1)    
    return(lista)

# Spostare tutti gli elementi pari all’inizio della lista
def es6(lista):
    # lista utili
    pari = []
    dispari = []
    # trovo elemnti pari e gli aggiungo alla lista pari altrimneti a dispari
    for i in lista:                
        if i % 2 == 0:
            pari.append(i)
        else:
            dispari.append(i)
    lista = pari + dispari # concateno le 2 liste
    return lista

#Restituire il secondo valore maggiore della lista.
def es7(lista):
    lista.remove(max(lista)) # elimino il valore piu alto della lista
    m = max(lista)           # trovo l'elemtneo piu alto della lista
    return m

# Restituire True se e solo se la lista è ordinata in senso crescente
def es8(lista):
    lista1 = sorted(lista) # creao una lista con gli elemneti ordinati
    if lista1 == lista:     # se sono uguali vuol dire che è ordinata
        return True
    else: 
        return False

# Restituire True se e solo se la lista contiene due elementi adiacenti duplicati 
def es9(lista):
    duplicati = [] # lista dove metto elementi duplicati
    for i in range(len(lista)-1):       # per tutti le posizioni della lista
        if lista[i] == lista[i + 1]:        # se elemneto della lista è uauale al suo succere
            duplicati.append(lista[i])
    if duplicati:                       # se la lista duplicati contiene elementi
        return True
    else:
        return False

# Restituire True se e solo se la lista contiene elementi duplicati 
def es10(lista):
    duplicati = []
    for i in lista:     # per tutti elementi della lista
        if lista.count(i) > 1 and i not in duplicati:   # se nella lista conta quel elemnto e e non è gia nella lista
            duplicati.append(i)                             # aggiungi elemento alla lista
    # se la lista duplicati contiene elementi
    if duplicati:
        return True, duplicati
    else:
        return False

def main():
    # lista partenza
    lista = [1, 32, 4, 9, 16, 234, 23, 65, 3, 2, 6, 19, 32]

    print(lista)
    # chiamo in eseguzione una funzione alla volta
    print(es1(lista))
    print(es2(lista))
    print(es3(lista))
    print(es4(lista))
    print(es5(lista))
    print(es6(lista))
    print(es7(lista))
    print(es8(lista))
    print(es9(lista))
    print(es10(lista))

if __name__ == "__main__":
    main()