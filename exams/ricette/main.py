def stampa(cibi, ingredienti, nome):
    costo = 0
    calorie = 0
    print(f"Per ricetta {nome}")
    print("Ingradienti: ")
    for ingradiente in ingredienti:
        print(f"{ingradiente[0]} - {ingradiente[1]}")
        for key, valore in cibi.items():
            if key == ingradiente[0]:
                c = (valore[0] * ingradiente[1]) / 1000
                costo += c
                c = (valore[1] * ingradiente[1]) / 1000
                calorie += c
    numero = len(ingredienti)
    print()
    print(f"Numero ingredienti: {numero}")
    print(f"Costo ricetta: {round(costo, 2)}")
    print(f"Calorie ricetta: {calorie}")
    print()

def crea_diz():
    diz = {}
    try:
        with open("cibi.txt", "r") as f:
            for line in f:
                line = line.strip().split(";")
                cibo = line[0]
                costo = float(line[1])
                calorie = float(line[2])
                diz[cibo] = costo, calorie
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}")
    return diz

def crea_lista(nome):
    lista = []
    try:
        with open(nome, "r") as f:
            next(f)
            for line in f:
                if line == "\n":
                    return lista
                else:
                    line = line.strip().split(";")
                    cibo = line[0]
                    quantita = float(line[1])
                    ingrediente = (cibo, quantita)
                    lista.append(ingrediente)
    except OSError as e:
        raise OSError(f"Erroe nel file {e.filename}")
    return lista

def main():
    try:
        scelta = int(input("Inserirre numero ricetta: "))
        if scelta == 1:
            nome = "fusilli_alle_olive.txt"
        elif scelta == 2: 
            nome = "polenta_concia.txt"
        else:
            raise KeyError("Numero ricetta inesistente.")
    except ValueError as e:
        raise ValueError("Inserire un numero.")
    ingredienti = crea_lista(nome)
    cibi = crea_diz()
    stampa(cibi, ingredienti, nome)

if __name__ == "__main__":
    main()