def crea_diz():
    diz = {}
    try:
        with open("glucometers.txt", "r") as f:
            for line in f:
                print(f"{line}")
                line = line.strip().split()
                user = line[0]
                ora = line[1]
                glicemico = int(line[2])
                dato = (ora, glicemico)
                if user in diz:
                    lista_dati = []
                    lista_dati.append(dato)
                    for key, valore in diz.items():
                        if key == user:
                            for i in valore:
                                lista_dati.append(i)
                    diz[user] = lista_dati
                else:
                    diz[user] = (dato)
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    print()

if __name__ == "__main__":
    main()