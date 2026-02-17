#richiesta input stringa
STRINGA = input("Inserire stringa da analizzare: ")
print()

# definizioni delle variabile che userremo
vocali = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
maiuscole = ""
lettere = ""
underscore = ""
conto = 0
posizione = []

# Ciclo che verifica per ogni posizione della stringa il carattere uno a alla volta 
for i in range(len(STRINGA)):
    carattere = STRINGA[i] # assegna a carattere, il carattere della posizione corrente 
    # Se carattere maiscolo salva carattere in maiscuole
    if carattere.isupper():
        maiuscole += carattere
    # Se posizione pari carattere è una lettera salva carattere in lettere
    if i % 2 == 0 and carattere.isalpha():
        lettere += carattere
    # Se carattere è un numero conta +1 e salva in conto
    if carattere.isdigit():
        conto += 1
    # Se carattere si trova nella lista vocali salva posizione in posizione
    if carattere in vocali:
        posizione.append(i)
    # Se carattere è lettere cambia carattere in _ e aggiungi a underscore
    if carattere.isalpha():
        carattere = "_"
        underscore += carattere
    else: #Se carattere è numero aggiungi a underscore
        underscore += carattere

# stampa risultati
print("1. Le sole lettere maiuscole della stringa: ", maiuscole)
print("2. Le lettere in posizioni pari nella stringa: ", lettere)
print("3. La stessa stringa in cui, al posto delle vocali (maiuscole o minuscole), vi sia un (_) underscore: ", underscore)
print("4. Il numero di cifre numeriche presenti nella stringa: ", conto)
print("5. La posizione di tutte le vocali presenti nella stringa: ", posizione)