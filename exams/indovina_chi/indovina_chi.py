def crea_diz1():
    personaggi = []
    try: 
        with open("personaggi.txt", "r") as f:
            keysLine = True
            keys = []

            for line in f:
                line = line.strip().split(";")

                if keysLine:
                    keys = line
                    keysLine =  False
                else:
                    personaggio = {}
                    for i in range(len(keys)):
                        try: 
                            personaggio[keys[i]] = line[i]
                        except IndexError:
                            print("Errore creazione lista")
                        except OSError:
                            print("Errore creazione lista")
                        if personaggio not in personaggi:
                            personaggi.append(personaggio)
        f.close()
    except FileNotFoundError or FileExistsError as e:
        print(f"File {e.filename} non esiste.")
    except OSError:
        print("Errore in crea_diz1")
    return personaggi         

def crea_diz2():
    diz = {}
    try: 
        with open("domande1.txt", "r") as f:
            for line in f:
                domanda, risposta = line.strip().split("=")
                diz[domanda] = risposta
        f.close()        
    except FileNotFoundError or FileExistsError as e:
        print(f"File {e.filename} non esiste.")
    except OSError:
        print("Errore in crea_diz1")
    return diz

def filtraggio(personaggi, domande, count):
    chiavi = list(domande.keys())
    caratteristica = chiavi[count]
    valore = domande[caratteristica]

    if not all(caratteristica in p for p in personaggi):
        print(f"La caratteristica '{caratteristica}' non è valida.")
    else: 
        personaggi = eliminazioene(personaggi, caratteristica, valore)
        return personaggi  
    
def eliminazioene(personaggi, caratteristica, valore):
    nuovi_personaggi = []
    for p in personaggi:
        if p.get(caratteristica) == valore:
            nuovi_personaggi.append(p)
    return nuovi_personaggi

def vittoria(personaggi):
    if len(personaggi) == 1:
        print("L'utente ha vinto.")
    else:
        print("Comptuer vince.")
    return

def stampare(personaggi, domande, count):
    chiavi = list(domande.keys())
    
    if count < len(chiavi):
        caratteristica = chiavi[count]
        valore = domande[caratteristica]
        print(f"Mossa{count} - Domanda {caratteristica} = {valore}")
        for personaggio in personaggi:
            stringa = ""
            for chiave, valore in personaggio.items():
                stringa += f" {valore}".rjust(10) + " | "
            print(stringa[:-2])
    else:
        pass

def main():
    personaggi = crea_diz1()
    domande = crea_diz2()
    count = 0
    for k in domande:
        personaggi = filtraggio(personaggi, domande, count)
        count += 1
        print()
        stampare(personaggi, domande, count)
    vittoria(personaggi) 

if __name__ == "__main__":
    main()