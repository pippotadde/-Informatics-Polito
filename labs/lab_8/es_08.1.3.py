import random

def main():  
    # varaibili 
    lista1 = []
    seq_cor = 0
    seq_mas = 0
    inizio = 0

    # genareare lista 
    for i in range(0, 20):          # ripeti da 1 a 20
        n = random.randint(1, 6)    # asssegna a n un numero casuale da 1 a 6 
        lista1.append(n)            # salva il numero nella lista

    for j in range(len(lista1) - 1): # per j che da 0 a 20(numero elementi lista)
        seq_cor = 0                        # reimposta conteggio sequenza corrente a 0 

        for i in range(j + 1, 20):     # per i che va da j(attuale + 1) fino a 20
            if lista1[i] == lista1[j]:  # se elemento pozione i è uguale al elemento alla psozione prima i 
                seq_cor += 1                    # aumenta il conteggio della sequneza di 1
            else: 
                break

        if seq_cor > seq_mas:                   # Se la sequenza corrente e magggiore della sequenza massima 
            seq_mas = seq_cor                       # La sequenza corrente diventa la sequneza massima 
            inizio = j                              # Salva il inizio che contenuto nella sequnenza massima
    
    for i in range(len(lista1)):                # i si ripetera da 0 a quanti elementi si sono in lista
        if i == inizio and seq_mas > 0:             # se i è alla posizione del inzio della sequenza e la sequenza esiste
            print("(", end=" ")                         # allora stampa una (
        print(lista1[i], end=" ")                   # stampa numero in posizione i
        if i == inizio + seq_mas and seq_mas > 0:   # se se i è alla posizione fine della sequenza e la sequenza esiste
            print(")", end=" ")                         # allora stampa una )

if __name__ == "__main__":
    main()