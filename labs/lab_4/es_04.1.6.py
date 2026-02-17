# Input valore numero
while True:
    try:
        numero = int(input("Inserisci un numero intero: "))
        break
    except ValueError:
        print("Inserire un numero.")


for i in range(2,numero): # Ciclo per analizzare tutti i numeri(i) tra 2 ed n
    primo=True # controllo se i è primo (partiamo presumento che i sia primo)
    for j in range(2,i): # Ciclo per tutti i numeri(j) da 2 a i
        if i % j == 0: # Se numero (i) diviso per i numeri(j)  da resto 0 allora non è primo
            primo=False # i non è primo
    if primo: # Se i è primo lo stampa
        print(i)