import random
def pile(n_pile, max_d):
    a = 1

def main():
    # lista ordinata
    fine = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    x = 45      # nuemro di carte
    mazzi = []  # lista vuota
    
    while x > 0:                # continua finche x è maggiore di 0
        n = random.randint(0, 45)   # assegna a n un numero casuale da 0 a 45
        x = x - n                   # togli da x il numero n
        if x < 0:                   # se x diventa negativo 
            x = x + n                   # raggiungi n (perche il numero di carte non può essere negativo)
        else: 
            mazzi.append(n)         # se va bene aggiungi a mazzi il nuovo mazzo n

    while mazzi != fine:       # continua finche mazzi è diverso dall lista fine    
        mazzi = list(filter(lambda x: x != 0, mazzi))   # GUARDA SOTTO
        a = len(mazzi)                   # a uguale a alla quanti elementi ci sono in lista mazzi
        for i in range(len(mazzi)):      # per tutte le i da 0 a lunghezza mazzi 
            mazzi[i] -= 1                       # togli da tutui i mazzi 1 (carta)
        mazzi.append(a)                  # aggiungi un nuovo mazzo(a)  a mazzi, composto da carte quanti mazzi ci sono in mazzi
        mazzi = list(filter(lambda x: x != 0, mazzi)) # GUARDA SOTTO
        print(mazzi)                     # spampa i mazzi 
    print(mazzi)

if __name__ == "__main__":
    main()

# list(filter(lambda x: x != 0, mazzi)) serve per rimuovere gli (le liste) 0 dalla lista mazzi 
    # comando list() serve per converte in lista. crea una nuova lista.
    # comando filter() Conserva solo gli elementi per i quali la funzione lambda restituisce True, per tutti gli elemneti di mazzi.
    # comando "lambda x: x != 0" Prende un argomento (elemnto in mazzi) x e restituisce True, se x non è uguale a zero, altrimenti restituisce False