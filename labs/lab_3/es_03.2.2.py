# Chiedi all'utente di inserire un voto
VOTO = input("Inserisci voto:")

# Controlla se il primo carattere inserito corrisponde al codice ASCII di 'A' (65)
if ord(VOTO) == 65:
    voto_numero = 4  # Assegna il valore 4 a   voto_numero
    carattere = VOTO[1]  # Estrai il secondo carattere dall'input
    # Controlla se il secondo carattere è il codice ASCII di '+'
    if ord(carattere) == 43:
        voto_numero = 4  # Modifica    voto_numero a 4
        print("Voto:",  voto_numero)  # Stampa il risultato
    # Altrimenti, controlla se il secondo carattere è il codice ASCII di '-'
    elif ord(carattere) == 45:
        voto_numero = 3.7  # Modifica  voto_numero a 3.7
        print("Voto:",  voto_numero)  # Stampa il risultato
    else:
        print("Voto:",  voto_numero)  # Stampa il risultato

# Ripeti lo stesso processo per i seguenti casi (B, C, D, F)
elif ord(VOTO) == 66:
    voto_numero = 3
    carattere = VOTO[1]
    if ord(carattere) == 43:
        voto_numero = 3.3
        print("Voto:",  voto_numero)
    elif ord(carattere) == 45:
        voto_numero = 2.7
        print("Voto:",  voto_numero)
    else:
        print("Voto:",  voto_numero)

elif ord(VOTO) == 67:
    voto_numero = 2
    carattere = VOTO[1]
    if ord(carattere) == 43:
        voto_numero = 2.3
        print("Voto:",  voto_numero)
    elif ord(carattere) == 45:
        voto_numero = 1.7
        print("Voto:",  voto_numero)
    else:
        print("Voto:",  voto_numero)

elif ord(VOTO) == 68:
    voto_numero = 1
    carattere = VOTO[1]
    if ord(carattere) == 43:
        voto_numero = 1.3
        print("Voto:",  voto_numero)
    elif ord(carattere) == 45:
        voto_numero = 0.7
        print("Voto:",  voto_numero)
    else:
        print("Voto:",  voto_numero)

elif ord(VOTO) == 70:
    voto_numero = 0
    carattere = VOTO[1]
    if ord(carattere) == 43:
        voto_numero = 0.3
        print("Voto:",  voto_numero)
    elif ord(carattere) == 45:
        voto_numero = 0
        print("Voto:",  voto_numero)
    else:
        print("Voto:",  voto_numero)
