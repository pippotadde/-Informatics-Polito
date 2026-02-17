#Variabili con i primi 2 numeri della sequenza 
#Creazione lista
a = 1
b = 1
lista = []

#aggiungi primi 2 numeri della sequenza a lista
lista.append(a)
lista.append(b)

# Ciclo che calcola ed aggiunge i successivi quattro elementi a lista
for i in range(4):
    c = a + b  # Calcolo del prossimo numero
    lista.append(c) #Aggiunge numero trovato a lista
    
    a = b  # b diventa il numero precendente ciè b
    b = c  # b diventa il numero successivo cioè c (risultato operazione)

#stampa lista
print(lista)