def penalita():
    lista = []
    try:
        with open("penalita.txt", "r") as f:
            for line in f:
                line = line.strip().split(":")
                lista.append(line)
                print()
    except OSError as e:
        print(f"Erorre in {e.filename}")
    return lista

def partecipanti():
    diz = {}
    try:
        with open("partecipanti.txt", "r") as f:
            for line in f:
                line = line.strip().split(":")
                diz[line[0]] = {
                "nome": line[1],
                }
    except OSError as e:
        print(f"Erorre in {e.filename}")
    return diz

def unione(lista, diz):
    partecipante = 0
    for i in lista:
        partecipante += 1
        partecipante = str(partecipante)
        diz[partecipante]["penalita"] = i
        somma = 0
        for p in i:
            p = int(p)
            somma += p
        diz[partecipante]["somma"] = somma
        partecipante = int(partecipante)
    diz = dict(sorted(diz.items(), key=lambda x: x[1]["somma"]))
    return diz

def stampa1(diz):
    print("Classifica:")
    for ch, g in diz.items():
        nome = g.get("nome")
        somma = g.get("somma")
        print(f"{nome:<20} {somma:>10} penalità")
    print()

def trova_sequenza(diz):
    for ch, value in diz.items():
        lista = value.get("penalita")
        count = 0
        max_count = 0
        for n in lista:
            n = int(n)
            if n == 0:
                count += 1
            else:
                max_count = max(max_count, count)  
                count = 0
        max_count = max(max_count, count)  
        diz[ch]["zeri"] = max_count
    stampa2(diz)

def stampa2(diz):
    key, bro_value = max(diz.items(), key=lambda x: x[1]["zeri"])
    print(f"Ha realizzato la più lunga sequenza {bro_value['nome']}, con {key}  prove consecutive superate senza errori")
    print()

def main():
    lista = penalita()
    diz_partecipanti = partecipanti()
    diz = unione(lista, diz_partecipanti)
    stampa1(diz)
    trova_sequenza(diz)
    exit()

if __name__ == "__main__":
    main()