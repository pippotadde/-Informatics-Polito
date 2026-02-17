from math import *

# Richiesta di input per la carica
while True:
    try:
        Q1 = float(input("Inserisci la prima carica: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

# Richiesta di input per la carica
while True:
    try:
        Q2 = float(input("Inserisci la seconda carica: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

# Richiesta di input per la carica
while True:
    try:
        R = float(input("Inserisci la distanza fra le carice: "))
        break
    except ValueError:
        print("Inserisci un numero valido.")

#Calcola la forza
F = (Q1 * Q2) / ( 4 * pi * R**2 * 8.854**-12)

#stampa risultato
print("La forza elettrica tra le due cariche è pari a: ",F)
