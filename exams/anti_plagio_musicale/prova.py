def crea_diz():
    try:
        brani = {}
        with open("brani.txt", "r") as f:
            for line in f:
                line = line.strip().split(":")
                nome = str(line[0])
                brano = line[1]
                brani[nome] = brano
    except OSError as e:
        print(f"Errore nel file {e.filename}")
    return brani

def plagio(brani):
    brani_visti = []
    for nome1, brano1 in brani.items():
        for nome2, brano2 in brani.items():
            if nome1 in brani_visti:
                pass
            else:
                if brano1 == brano2 and nome1 != nome2:
                    print(f"{nome1}  è un PLAGIO di {nome2}")
                    brani_visti.append(nome2)
                else:
                    pass

def sistema_diz(brani):
    diz = {}
    for nome, brano in brani.items():
        note = brano.strip().split(" ")
        diz[nome] = note
    return diz

def copiatura(brani):
    brano_visto = []
    for nome1, testo1 in brani.items():
        for nome2, testo2 in brani.items():
            if nome1 == nome2:
                continue
            else:
                count = 0
                for nota1, nota2 in zip(testo1, testo2):
                    if nota1 == nota2:
                        count += 1
                        if count >= 4:
                            brano_visto.append(nome2)
                            print(f"{nome1} è una COPIATURA di {nome2}")
                            break  # Se abbiamo trovato quattro note consecutive uguali, esci dal ciclo interno
                    else:
                        count = 0
                


        


def sospetto():
    pass


def main():
    print()
    brani = crea_diz()
    plagio(brani)
    print()
    brani = sistema_diz(brani)
    copiatura(brani)
    print()
    sospetto()

if __name__ == "__main__":
    main()
