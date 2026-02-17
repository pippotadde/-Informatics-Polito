# Variali
lista = []
count = 0
somma = 0
pari = 0
dispari = 0

# Ciclo rischiesta input
while True:
    # Richiesta input
    count += 1
    valore = input(f"Inserire valore {count} (stopare con spazio ' ') ") # f in print per formatazione corretta e variabili {}
    # ferma richiesta se valore inseirito è uguale a " "
    if valore == " ":
        break
    # Se è un numero.
    try:
        numero = float(valore) # Trasforma valore in numero
        lista.append(numero) # Aggiungi i numero alla lista
        somma = sum(lista) # Calcola somma della lista
        lista_str = " + ".join(map(str, lista)) # Crea una stringa che metta " + ", tra ogni valore della lista
        print(f"La somma: {lista_str} = {somma}") # Stampa somma partiale
        if numero % 2 == 0: # Se pari
            pari += 1
        else: # Altrimenti
            dispari += 1
    except ValueError: # Se non è un numero
        print("Erorre")

# Trovo massimo e minimo
massimo = max(lista)
minimo = min(lista)

#Stampa finale
print()
print("Somma Finale: ", somma) 
print("Il valore masssimo è: ", massimo)
print("Il valore minimo è: ", minimo)
print("I numero di valori pari sono : ", pari)
print("I numero di valori dipsari sono : ", dispari)