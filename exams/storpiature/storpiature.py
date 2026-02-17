def quanti_nomi():
    lista = []
    try:
        with open("nomi.txt", "r") as f:
            for line in f:
                lista.append(line.strip())
        f.close()
    except FileNotFoundError or FileExistsError as e:
        print(f"Il file {e.filename}, non esiste.")
    except OSError:
        print("Promblema nel file.")
    return lista

def possibili_nomi(nome):
    possibili_parole = []
    for i in range(len(nome)):
        for lettera in 'abcdefghijklmnopqrstuvwxyz':
            nuova_parola = nome[:i] + lettera + nome[i + 1:]
            possibili_parole.append(nuova_parola)
    return possibili_parole

def trova(lista):
    lista_parole = []
    try: 
        with open("parole_italiane.txt", "r") as f:
            contenuto = f.read().strip().lower()
            for parola in lista:
                if parola.strip().lower() in contenuto:
                    lista_parole.append(parola)
    except FileNotFoundError or FileExistsError as e:
        print(f"Il file {e.filename}, non esiste.")
    except OSError:
        print("Promblema nel file.")
    return lista_parole

def print1(nome, lista):
    print(f"Nome: {nome}")
    if not lista:
        print("Non è possibile storpiare il nome :-(")
    else:
        visti = set()
        for parola in lista:
            parola_m = parola.lower()
            if (parola_m not in visti) and (parola_m != nome.lower()) :
                print(parola_m)
                visti.add(parola_m)
        print()

def main():
    print()
    lista = quanti_nomi()
    for nome in lista:
        lista2 = possibili_nomi(nome)
        lista3 = trova(lista2)
        print1(nome, lista3)
    print()

if __name__ == "__main__":
    main()