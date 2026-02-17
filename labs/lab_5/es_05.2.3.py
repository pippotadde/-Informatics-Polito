# input popolazione iniziale di prede
while True:
    try:
        x = float(input("Inserire poplazione prede: ")) 
        if x > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input popolazione iniziale di predatori
while True:
    try:
        y = float(input("Inserire poplazione predatori: ")) 
        if y > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input A tasso di incremento popolazione prede
while True:
    try:
        A = float(input("Inserire il tasso di incremento prede: ")) 
        if A > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input B tasso di decremento popolazione prede
while True:
    try:
        B = float(input("Inserire il tasso di decremento prede: ")) 
        if B > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input C tasso di decremento popolazione predatori
while True:
    try:
        C = float(input("Inserire il tasso di decremento predatori: ")) 
        if C > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input D tasso di incremento popolazione predatori
while True:
    try:
        D = float(input("Inserire il tasso di incremento predatori: ")) 
        if D > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")
# input n numero  di periodi da simulare
while True:
    try:
        N = int(input("Inserire numero di periodi da simulare: ")) 
        if N > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Varabili
dx = 0
dy = 0

# Calcolo per N volte 
for i in range(0, N):
    # Calcoli
    dx = (A * x) - (B * x * y)
    dy = - (C * x) + (D * x * y)    

    x = x * (1 + A - (B * y))        # Calcolo il numero prede 
    y = y * (1 - C + (D * x))        # Calcolo il numero predatoru

    # Traformo risultati in numeri interi
    x = int(x)
    y = int(y)   

    # Stampo
    print(f"Numero prede: {x} - numero predatori: {y}")
    print(f"Tasso cambiamento prede: {dx} - Tasso cambiamento predatori: {dy}") 