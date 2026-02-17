a = 1
b = 1

#stampo primi 2 numeri sequenza
print(a)
print (b)

# Ciclo che calcola e stampa i successivi quattro elementi
for i in range(4):
    c = a + b  # Calcolo del prossimo numero
    print(c)
    
    a = b  # b diventa il numero precendente ciè b
    b = c  # b diventa il numero successivo cioè c (risltata operazione)