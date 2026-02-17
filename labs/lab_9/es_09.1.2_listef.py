# stampa numeri da 1 a 10
def es1(l):
    for i in range(1, 11):
        l.append(i)
    print(l)

# stampa numeri pari da 1 a 20
def es2(l):
    for i in range(21):
        if i % 2 == 0:
            l.append(i)
    print(l)

# stampa la potenza quadrata dei numeri da 1 a 10
def es3(l):
    for i in range(1, 11):
        l.append(i**2)
    print(l)

# stampa 10 zeri
def es4(l):
    l = l + [0] * 10
    print(l)

# boh stampa numeri senza logica
def es5(l):
    for i in range(1, 5):
        l.append(i**2)
    l.append(9)
    l.append(7)
    l.append(4)
    l.append(9)
    l.append(11)
    print(l)    

# stmpa 10 numeri altenando 0 e 1 
def es6(l):
    for i in range(10):
        if i % 2 == 0:      # se numero da 0 a 9 e pari 
            l.append(0)
        else:
            l.append(1)
    print(l)

# stampa 2 volte numeri da 1 a 4
def es7(l):
    for i in range(2):
        for j in range(5): 
            l.append(j)
    print(l)

def main():
    l = []
    # chiamo le funzioni
    es1(l)
    l = []  # svuota la lsita
    es2(l)
    l = []
    es3(l)
    l = []
    es4(l)
    l = []
    es5(l)
    l = []
    es6(l)
    l = []
    es7(l)
    l = []

if __name__ == "__main__":
    main()