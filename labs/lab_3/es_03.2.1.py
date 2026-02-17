# Chiedi all'utente di inserire tre numeri interi
n1 = int(input("Inserisci primo numero: "))
n2 = int(input("Inserisci secondo numero: "))
n3 = int(input("Inserisci terzo numero: "))


if n1 < n2 < n3:        # Verifica se i numeri sono in ordine crescente
    print("Crescente")

elif n1 > n2 > n3:      # Verifica se i numeri sono in ordine decrescente
    print("Decrescente")
else:                   #se nessuna è vera allora:
    print("Nessuna delle due")
