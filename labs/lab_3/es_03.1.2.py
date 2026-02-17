STRINGA = input("Inserire stringa da analizzare: ")
print()

# 1 verifica, se contiene soltanto lettere.
risultato = STRINGA.isalpha()
if risultato:  # Stampa se è vera.
    print("La stringa contiene solo lettere.")
    print()

# 2 verifica, se contiene soltanto lettere e se sono tutte maiuscole
risultato = STRINGA.isalpha() and STRINGA.isupper()
if risultato:
    print("La stringa contiene solo lettere maiuscole.")
    print()

# 3 verifica, se contiene soltanto lettere e se sono tutte minuscole
risultato = STRINGA.isalpha() and STRINGA.islower()
if risultato:
    print("La stringa contiene solo lettere minuscole.")
    print()

# 4 verifica, se contiene soltanto cifre numeriche decimali
risultato = STRINGA.isdigit()
if risultato:
    print("La stringa contiene solo cifre numeriche decimali.")
    print()

# 5 verifica, se contiene soltanto lettere e cifre
risultato = STRINGA.isalnum()
if risultato:
    print("La stringa contiene solo lettere e cifre.")
    print()

# 6 verifica, se inizia con una lettera maiuscola
risultato = STRINGA[0].isupper()
if risultato:
    print("La stringa inizia con una lettera maiuscola.")
    print()

# 7 verifica, se finisce con un punto
risultato = STRINGA.endswith(".")
if risultato:
    print("La stringa finisce con un punto.")
    print()
