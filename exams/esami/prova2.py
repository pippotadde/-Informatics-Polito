def read_esami():
    esami = [] # lista che conterra le informazioni utili di ciascun esame
    try:   # gesione errori
        with open("esami_log.txt", "r") as f: # apri il file come f
            for line in f:                      # per ogni riga del file
                line = line.strip().split(",")      # dividi le infomzaioni senza spazi, separate da virgola.
                # Assegna le infromazioni alle variabili
                matricola = line[0]
                tipo = line[2]
                data = line[1]
                voto = line[3]

                # Cerca se l'esame è già presente nella lista degli esami
                esame_presente = None               
                for e in esami:                         # per tutti gli esami i esami
                    if e['tipo'] == tipo:                   # se l'elemento ha lo stesso nome
                        esame_presente = e                      # assegna ad esame precedente il nome del esame
                        break                           # se non trvoa corrispondenza rimane None
            
                # Se l'esame è già presente
                if esame_presente:
                    if matricola in esame_presente: # cerca SE lo studente ha già sostenuto l'esame
                        # SE la data è più recente aggiona le informzaioni
                        if esame_presente[matricola]["data"] < data:
                            esame_presente[matricola] = {
                                "data": data,
                                "voto": voto
                            }
                    else:
                        # Se lo studente non ha ancora sostenuto l'esame, aggiungi l'informazione
                        esame_presente[matricola] = {
                            "data": data,
                            "voto": voto
                        }
                # Altrimenti se l'esame non è presente
                else:
                # crea una nuova voce nella lista degli esami
                    esami.append({
                        'tipo': tipo,
                        matricola: {
                            "data": data,
                            "voto": voto
                        }
                    })
    # Errori
    except FileNotFoundError as e:
        print(f"Il file {e.filename} non trovato.")
    except OSError:
        print("Errore durante la lettura del file")
    return esami # ritno lista con infomrazioni

def read_cuf():
    cfu_dict = {} # diz. contenerte informazioni esami
    try: # prova se da errore
        with open("cuf_dati.txt", "r") as f:    # arpi file come f
            for line in f:                          # per ogni riga del file f
                line = line.strip().split(",")          # assegna a lista, valori senza spazi che trova nella riga reparati da una ,
                if len(line) == 3:                          # se linea ha 3 eelemnte 
                    cfu_dict[line[0]] = {                   # Aggiungo dizionario
                        "cfu": int(line[1]),
                        "obligatorio": int(line[2]),
                    }
                else:   # altrimneti errore
                    print(f"I dati {line}, non sono completati corretamente")
    # Gestione errori
    except FileNotFoundError or FileExistsError as e:
        print(f"Il file {e.filename} non trovato.")
    except OSError:
        print(f"Errore in read_cuf")
    return cfu_dict # ritona dizionario

def analisi_studenti(esami, cfu_dict):
    studenti = {}   
    for esame in esami:    # itera la lista esami
        tipo_esame = esame['tipo']  # aseegna a tipo_esame, il tipo di esame contenuto nelz
        for studente, info in esame.items():    # itero(2) i sotto gli elementi di esami
            if studente != 'tipo':  # se la chiave è diversa da tipo, quinid è una matricola
                
                # Assegno a cfu quanto vale, recuprendolo da cfu_dict
                cfu = cfu_dict.get(tipo_esame, {}).get("cfu", 0) # assegnoa cfu, dal cfu_diz che ha chaive ugulae a tipo_esmame
                
                # Assegno a obbligatorio ciò che riporta il diz con informazioni sugli esami
                obbligaotrio = cfu_dict.get(tipo_esame, {}).get("obligatorio", 0)
                if obbligaotrio == 1:   # se uguale a 1 allora l'esame è obbligatorio
                    minimo_cfu = cfu
                else:
                    minimo_cfu = 0

                # Assegno voto esame 
                if (info["voto"]) == "30L":
                    voto = 33   # Se voto è 30 e lode allora 33 punti
                elif (info["voto"]) == ("A" or "R"):
                    voto = 0    # Se voto è assente o ritirato allora 33 punti
                else: # altrimneti assegno voto 
                    voto = int(info["voto"])
                
                # Se studente è gia in studenti aggiuno le sue infomazioni
                if studente in studenti:
                    studenti[studente]["somma_voti"] += voto
                    studenti[studente]["somma_cfu"] += cfu
                    studenti[studente]["minimo"] += minimo_cfu
                    studenti[studente]["numero_esami"] += 1
                else: # altrimenti lo aggiungo a studneti
                    studenti[studente] = {
                        "somma_voti": voto,
                        "somma_cfu": cfu,
                        "minimo":  minimo_cfu,
                        "numero_esami": 1
                    }
    return studenti

def print1(studenti):
    print()
    # Per ogni studenti, per ogni elemento
    for matricola, info in studenti.items():
        # calcolo le informazioni delllo studente e le assegno a varsibili
        somma = info["somma_cfu"]
        minimo = info["minimo"]
        media = info["somma_voti"] / info["numero_esami"]

        # Verifico se rispetta, l'idenieta
        if somma >= 30 and minimo >= 10:
            idoneo = "si"
        else:
            idoneo = "no"
        
        # stampo risultati
        print(f"Studente: {matricola}")
        print(f"con {somma} CFU totali, {minimo} CFU obbligatori, media: {media:.2f}, idoneo alla laurea: {idoneo}")
        print()

def main():
    esami = read_esami()
    cfu = read_cuf()
    studenti = analisi_studenti(esami, cfu)
    print1(studenti)

if __name__ == "__main__":
    main()