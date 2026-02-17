# Verifica che l'input sia di 20 caratteri e contenga solo le lettere 'ACTG'
while True:
    DNA_L = input("Inserire DNA di 20 cifre ('A','C','T','G'): ")

    if len(DNA_L) == 20 and all(char in 'ACTG' for char in DNA_L):
        break
    else:
        print("Valore non valido.")

# Verifica se DNA_C sia esattamente di 3 caratteri.
while True:
    DNA_C = input("Inserire sequenza breve di 3 caratteri: ")

    if len(DNA_C) == 3:
        break
    else:
        print("Deve contenere 3 caratteri.")

# Verifica se la sequenza breve è contenuta nella sequenza lunga.
if DNA_C in DNA_L:
    inizio = DNA_L.find(DNA_C) + 1 # Guarda da che carattere inizia, e aggiungi uno perhè parte da 0
    conto = DNA_L.count(DNA_C) # conta quante volte DNA_L contiene DNA_c
    print("Il DNA contienre il valore dal carattere numero ", inizio," e ne contiene ", conto, " volte")
else: 
    print("Non contiene la sequenza")
