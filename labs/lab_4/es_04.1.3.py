# Input valore numero
while True:
    try:
        n = int(input("Inserirre un valore: "))
        break
    except ValueError:
        print("Inserire un numero.")

# Stampa cubo di *
for i in range(n):
    print("*" * n)

print() # Stampa spazio

# Stampa la parte superiore del cubo
for i in range(1, n + 1): # incremento da 1 a n
    print(" " * (n - i) + "*" * (2 * i - 1))

# Stampa la parte inferiore del cubo
for i in range(n - 1, 0, -1): # decremento da "n-1" a "0" andando indietro di 1
    print(" " * (n - i) + "*" * (2 * i - 1))
