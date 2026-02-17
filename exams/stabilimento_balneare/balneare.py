def lettura_stabilimento():
    stabilimento = []
    try: 
        with open("stabilimento.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(",")
                if len(line) == 4:
                    stabilimento.append({
                        "ombrelloni": int(line[0]),
                        "costo_o": int(line[1]),
                        "sdrai": int(line[2]),
                        "costa_s": int(line[3])
                    })
                else:
                    print("Dati nel file, non corretamente inserirti.")
    except FileNotFoundError or FileExistsError as e:
        print(f"File {e.filename} trovato")
    except OSError:
        print(f"Errore in lettura_stabilimento.")
    return stabilimento
                     
def cerca_posti(stabilimento, nome, ombrelloni, sdrai, budget):
    for posto in stabilimento:
        if posto["ombrelloni"] >= ombrelloni and posto["sdrai"] >= sdrai:
            soldi = (posto["costo_o"] * ombrelloni + posto["costa_s"] * sdrai)
            if soldi <= budget:
                posto["ombrelloni"] -= ombrelloni
                posto["sdrai"] -= sdrai
                p = [nome, ombrelloni, sdrai]
                print("Posto prenotato correttamente.")
                return stabilimento, p, soldi
    print("Non ci sono disponibilità.")
    return stabilimento, 0, 0

def uscita(lista, nome, stabilimento):
    if not lista:
        print("La lista è vuota.")
    else:
        for prenotazione in lista:
            if nome[0] == prenotazione[0].strip():
                nome, ombrelloni, sdrai = prenotazione
                for posto in stabilimento:
                    posto["ombrelloni"] += int(ombrelloni)
                    posto["sdrai"] += int(sdrai)
                    print(f"Prenotazione annullata per {nome}. Posti restituiti correttamente.")
                    return stabilimento
                print(f"Fila non trovata nell'elenco degli stabilimenti.")
                return stabilimento
        print(f"{nome[0]} non trovato nella lista delle prenotazioni.")

    return stabilimento

def ingresso_uscite(stabilimento):
    try: 
        lista_persone = []
        guadagno = 0
        with open("ingressi-uscite.txt", "r") as f:
            for line in f:
                line = line.strip("\n").split(",")
                if len(line) == 4:# entrato
                    nome = str(line[0])
                    ombrelloni = int(line[1])
                    sdrai = int(line[2])
                    budget = int(line[3])
                    stabilimento, p, soldi= cerca_posti(stabilimento, nome, ombrelloni, sdrai, budget)
                    if p == 0:
                        pass
                    else:
                        lista_persone.append(p)
                    guadagno += soldi
                else: # uscite
                    stabilimento = uscita(lista_persone, line, stabilimento)
            return guadagno          
    except FileNotFoundError or FileExistsError as e:
        print(f"File {e.filename} trovato")
    except OSError:
        print(f"Errore in ingresso_uscite.")
    return 

def main():
        stabilimento = lettura_stabilimento()
        guadagno = ingresso_uscite(stabilimento)
        print(f"Il guadagno della giornata e stato di {guadagno} euro.")

if __name__ =="__main__":
    main()