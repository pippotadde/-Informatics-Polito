STRINGA = input("Inserire stringa da analizzare: ")
print()

vocali_lista = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
maiuscole = ""
numeri = ""
underscore = ""
conto = 0
posizione = []

# Verifiva
for i in range(len(STRINGA)):
    carattere = STRINGA[i]

    if carattere.isupper():
        maiuscole += carattere

    if i % 2 == 0 and carattere.isalpha():
        numeri += carattere

    if carattere.isdigit():
        conto += 1
    
    if carattere in vocali_lista:
        posizione.append(i)

    if carattere.isalpha():
        carattere = "_"
        underscore += carattere
    else:
        underscore += carattere

print("1. Le sole lettere maiuscole della stringa: ", maiuscole)
print("2. Le lettere in posizioni pari nella stringa: ", numeri)
print("3. La stessa stringa in cui, al posto delle vocali (maiuscole o minuscole), vi sia un (_) underscore: ", underscore)
print("4. Il numero di cifre numeriche presenti nella stringa: ", conto)
print("5. La posizione di tutte le vocali presenti nella stringa: ", posizione)