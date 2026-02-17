# programma per scomporre in fattori primi un numero intero

n = int(input("Inserire numero da scomporre: "))

d = 2

while n > 1:
    if n % d == 0:
        print(d)
        n //= d   # oppure   n = n // d
    else:
        d += 1    # oppure   d = d + 1

print(n)