def stampa(totale, dimenticato, dovuto):
    print(f"Totale speso: {round(totale, 2)} euro")
    print(f"Totale dovuto: {round(dovuto, 2)} euro")
    print("Prodotti mancanti: ")
    for elemento in dimenticato:
        print(f"{int(elemento[1])} - {elemento[0]}")

def calcolo(comprato):
    dovuto = 0
    for elemento in comprato:
        prodotto = elemento[1] * elemento[2]
        dovuto += prodotto
    return dovuto

def confronto(lista, diz):
    comprato = []
    dimenticato = []
    for elemento in lista:
        if elemento[0] in diz:
            if elemento[1] <= diz[elemento[0]][1]:
                ok = [elemento[0],  diz[elemento[0]][0], elemento[1]]
                comprato.append(ok)
            else:
                dim = elemento[1] - diz[elemento[0]][1]
                ok = [elemento[0], dim]
                dimenticato.append(ok)
                ok = [elemento[0],  diz[elemento[0]][0], diz[elemento[0]][1]]
                comprato.append(ok)
        else:
            dimenticato.append(elemento)
    return comprato, dimenticato

def crea_diz():
    totale = 0
    diz = {}
    try:
        with open("scontrino.csv", "r") as f:
            for line in f:
                line = line.strip().split(",")
                costo = float(line[1])
                totale += costo
                if line[0] in diz:
                    diz[line[0]][1] += 1
                else:
                    diz[line[0]] = [costo, 1]
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz, totale

def crea_lista():
    lista = []
    try:
        with open("lista.csv", "r") as f:
            for line in f:
                line = line.strip().split(",")
                prodotto = line[0]
                qunatita = int(line[1])
                p = [prodotto, qunatita]
                lista.append(p)
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return lista

def main():
    lista = crea_lista()
    diz, totale = crea_diz()
    comprato, dimenticato = confronto(lista, diz)
    dovuto = calcolo(comprato)
    stampa(totale, dimenticato, dovuto)

if __name__ == "__main__":
    main()