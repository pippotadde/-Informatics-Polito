# inseririre clineti per classifica
def add_customers(sales, customers):
    print("Inserire nome cliente e l'imposto speso. (es: Marco 13) ")
    while True: # finchè e vara
        print("Inserire z per uscire.") 
        a = input("Cliente: ") # input
        
        if a.lower() == "z":    # conversti a minuscolo se input uguale z
            name_of_best_customer(sales, customers) # manda liste alla prossima lista
            break                   # rompi il cilo
        else: # altrimenti
            a = a.split()   # togli gli spazi da a

        if len(a) == 2: # se a è composto da 2 elementi
            try:    # prova a
                customers.append(a[0]) # aggiungere il primo valori " nome" alla lista clienti 
                b = float(a[1]) # traforma il secondo elemento in numero
                sales.append(b) # agggiungi il valore alla lista prezzo della spesa
                print("Cliente aggiunto corretamente.") 
            except ValueError: # se non riesce a fare ciò
                print("Errore: Inserire un valore numerico valido per l'imposta.")
        else: # sempre se non riesce a fare ciò
            print("Errore: Inserire nome cliente e l'imposta spesa nel formato corretto.")

def name_of_best_customer(sales, customers):
    if sales:   # se lista non è vuota
        bro = sales.index(max(sales))   # assegna alla varaibile la posizione della spesa maggiore (che sara la stessa del utente
        print("Il cliente con la spesa più alta è:", customers[bro]) # stampa la posizione del utente con la spesa maggiore
    else:
        print("non ci sono stati clienit oggi.")
    exit()

def main():
    # liste
    customers = []
    sales = []

    # funzioni
    add_customers(sales, customers)

    name_of_best_customer(sales, customers)

if __name__ == "__main__":
    main()