from math import *  # import math per il pi greco

# Inizializzazione delle variabili
r1, r2, r3, r4, r5, r6 = 0, 0, 0, 0, 0, 0

# Funzione per calcolare il volume di una sfera
def sphere_volume(r): 
    global r1
    r1 = (4 / 3) * (r ** 3) * pi 
    return r1

# Funzione per calcolare la superficie di una sfera
def sphere_surface(r):
    global r2
    r2 = 4 * (r ** 2) * pi
    return r2

# Funzione per calcolare il volume di un cilindro
def cylinder_volume(r, h):
    global r3
    r3 = (r ** 2) * h * pi
    return r3

# Funzione per calcolare la superficie di un cilindro
def cylinder_surface(r, h): 
    global r4
    r4 = (2 * (r ** 2) * pi) + 2 * r * h * pi
    return r4

# Funzione per calcolare il volume di un cono
def cone_volume(r, h):
    global r5
    r5 = (1 / 3) * (r ** 2) * h * pi
    return r5

# Funzione per calcolare la superficie di un cono
def cone_surface(r, h):
    global r6
    r6 = (r ** 2 * pi) + (r * pi * (sqrt(h ** 2 + r ** 2)))
    return r6

# Input del raggio
while True: 
    try:
        r = float(input("Inserire il raggio: "))
        if r > 0:
            break
    except ValueError:
        print("Inserire un valore valido. ")

# Input dell'altezza
while True: 
    try:
        h = float(input("Inserire l'altezza: "))
        if h > 0:
            break
    except ValueError:
        print("Inserire un valore valido. ")

# Calcoli
r1, r2, r3, r4, r5, r6 = sphere_volume(r), sphere_surface(r), cylinder_volume(r, h), cylinder_surface(r, h), cone_volume(r, h), cone_surface(r, h)

# Output dei risultati
print("Sfera")
print(f"Il volume della sfera: {r1}")
print(f"La superficie della sfera: {r2}")
print("Cilindro")
print(f"Il volume del cilindro: {r3}")
print(f"La superficie del cilindro: {r4}")
print("Cono")
print(f"Il volume del cono: {r5}")
print(f"La superficie del cono: {r6}")
