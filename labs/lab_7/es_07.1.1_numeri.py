# varaibili
numeri = [] 
somma = 0
stringa = ""

# input utente
while True:
    input_valore = input("Inserire valore: ")
    if input_valore == " ":                         # se stringa 
        break                                           # rompe ciclo
    try: 
        n = int(input_valore)                       # traforma valore in numero
        if n > 0:                                   # se numero è positivo
            numeri.append(n)                            # aggiunge numeor alla lista
    except ValueError:                             # se input da errore 
        print("Inserire un valore valido.")

for i in range(len(numeri)):    # per i che va da  o atutte le posizioni di numiri
    if i % 2 == 0:                 # se i diviso 2 da resto zero (pari)
        somma += numeri[i]              # allora aggiungo a somma i valore di i
        stringa += str(numeri[i])       # e aggiungo alla stinga in numero i
    else:                           # altrimenti
        somma -= numeri[i]              # tolgo da somma il valore di i
        stringa += f" - {numeri[i]} + " # aggiungo a stinga simbolo -, il valore i e il simbolo +

print(f"{stringa} = {somma}") # stampa la stringa