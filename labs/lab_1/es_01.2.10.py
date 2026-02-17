# Creazione della scacchiera 5x5 e mostrare l'output
for colonna in range(5): #ciclo for dove varabile colonna passa da 0 a 4 rigauando riga finisce ciclo
    for riga in range(5): #ciclo for dove varabile riga  da 0 a 4 
        if (colonna + riga) % 2 == 0: #se colonna + riga è pari stampa 0
            print("0", end=" ")
        else: # se dispari stampa 1
            print("1", end=" ")
    print()  # Vai a capo alla fine di ogni riga