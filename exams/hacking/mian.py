def stampa(sospetti, diz_ok, diz_forse):
    print("Elenco transazioni sospette:")
    for prodotto1, originari in diz_ok.items():
        for prodotto2, rivenditori in diz_forse.items():
            if prodotto1 == prodotto2:
                if prodotto1 in sospetti:
                    print(f"codice prodotto: {prodotto1}")
                    print(f"codice rivendtori ufficili: {originari}")
                    print(f"codice riveditori generali: {rivenditori}")
                    print()

def confronto(diz_ok, diz_forse):
    sospetti = []
    for prodotto1, originari in diz_ok.items():
        for prodotto2, rivenditori in diz_forse.items():
            if prodotto1 == prodotto2:
                for originario in originari:
                    for rivendiotre in rivenditori:
                        if rivendiotre != originario:
                            sospetti.append(prodotto1)
    return sospetti

def crea_diz(name):
    diz = {}
    try:
        with open(name, "r") as f:
            for line in f:
                line = line.strip().split()
                prodotto = line[0]
                rivenditori = line[1]
                if prodotto in diz:
                    diz[prodotto].append(rivenditori)
                else:
                    diz[prodotto] = [rivenditori]
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz 

def main():
    diz_prodotti = crea_diz("prodotti.txt")
    diz_acquisti = crea_diz("acquisti.txt")
    sospetti = confronto(diz_prodotti, diz_acquisti)
    stampa(sospetti, diz_prodotti, diz_acquisti)

if __name__ == "__main__":
    main()