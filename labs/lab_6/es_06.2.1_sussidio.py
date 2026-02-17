# Definizione della funzione per calcolare il sussidio economico
def sussidio_economico(reddito, figli):
    if 30000 < reddito < 40000 and figli >= 3:
        # Se il reddito è compreso tra 30000 e 40000 e ci sono almeno 3 figli
        sussidio = 1000 * figli
    elif 20000 < reddito < 30000 and figli >= 2:
        # Se il reddito è compreso tra 20000 e 30000 e ci sono almeno 2 figli
        sussidio = 1500 * figli
    elif reddito < 20000 and figli >= 0:
        # Se il reddito è inferiore a 20000 e ci sono almeno 0 figli
        sussidio = 2000 * figli
    else:
        # In tutti gli altri casi, il sussidio è zero
        sussidio = 0
    return sussidio

# Input per il reddito annuo
while True:
    try:
        reddito = int(input("Inserire reddito annuo: "))
        if reddito > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Input per il numero di figli
while True:
    try:
        figli = float(input("Inserire numero figli: "))
        if figli >= 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Calcolo del sussidio
sussidio = sussidio_economico(reddito, figli)

# Output del risultato
print(f"Ha diritto a un sussidio di: {sussidio}")
