# Apri il file "input.txt" in modalità di lettura ("r") con encoding UTF-8
f = open("input.txt", "r")
    # Leggi ogni riga del file
for linea in (f, 0, -1):
    # Stampa il commento e la linea
    print(f.readline())