# Apri il file "input.txt" in modalità di lettura ("r") con encoding UTF-8
f = open("input.txt", "r", encoding="utf-8")
    # Leggi ogni riga del file
for i, linea in enumerate(f, 1):
    # Stampa il commento e la linea
    print(f"/* {i} */ {linea.strip()}")