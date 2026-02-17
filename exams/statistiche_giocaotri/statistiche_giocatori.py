# fuzione che legge e crea dizionario.
def fileRead(path):
    data = []

    with open(path, 'r', encoding = 'utf-8') as f:  # Apro il file, e lo chiamo f
        keysLine = True # Variabile boolena utile 
        keys = []       # Lista Chiavi
        
        for line in f:  # per tutte le liane nel file f
            line = line.strip().split(',')  # Assegno alla lista linea, le stringhe saparate da ,

            # Solo per prima righa
            if keysLine:    # se la variabile è vera
                keys = line # key è uguale alla lista line
                keysLine = False    # metto varibile su falso 
                continue            # continua

            record = {} # dizionario record
            # ciclo per creazione dizionario e assegnazione chiavi vaolri per ogni giocatore
            for i in range(len(keys)):  # per tutti i volori "i" contenuti nella lista key
                try: # prova gestione errori
                    record[keys[i]] = int(line[i]) # Aggiungi al diz, con chiave key posizione i, l'elemtento intero della lista line posizione i
                except ValueError:  # Errore volre non corretto
                    record[keys[i]] = line[i] 
            
            data.append(record) # aggiunig alla lista data, le statische dei giocatori
    return data # ritorna lista di dizionari a  main

# funzione stampa
def printL(list, n1, n2):   
    for i in range(n1, n2): # da i cha assume i valori da n1 a n2
        print(list[i]) # stampa tutti gli elementi (in posizion i)
    print()

# funzione studio dei dati 
def effAnalysis(data):
    for d in data: # per tutti giocatori contenuti in data 
        if d['position'] == 'FW': # se dato, posizione (ruolo) è FW allora:
            d['efficiency'] = (d['goals'] + d['assists'] - d['offsides']) / d['minutes'] # calcolo efficenza, in base dati.
        elif d['position'] == 'MF': # se dato, posizione (ruolo) è MF allora:
            try: # gestione
                d['efficiency'] = (d['interceptions'] + d['ball_recoveries'] + (d['assists'] / d['crosses'])) / d['minutes']
            except ZeroDivisionError: # se divide per 0 allora:
                d['efficiency'] = (d['interceptions'] + d['ball_recoveries']) / d['minutes'] # calcolo efficacia, in base ai dati
        else: # alrimenti assegna a giocatore attuala efficia = 0
            d['efficiency'] = 0.0

    # Ordine lista data. (con meotodo sorted)
    data = sorted(data, key = lambda x: x['efficiency'], reverse = True) # funzione lamba x che prende l'effeicenza di tutti i giocatori, che verra usata da sorted in ordine decrescente.
    data = sorted(data, key = lambda x: x['position']) # ordina la lista data in ordine crescente in base al valore del campo 'position'
    # print
    print("\n-- CENTROCAMPISTI PIU' EFFICACI --\n")
    print('| {:20} | {:17} | {:10} |\n'.format('Nome', 'Squadra', 'Efficienza')) # print format.
    # Per i cha va 0 a qunati elementi ci sono nella lista data (per ciclare tutti i giocaotri)
    for i in range(len(data)): 
        if data[i]['position'] == 'MF': # se la posizione del giocatore è uguale a MF
            # printa con format i primi 3 giocatori 
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i]['player'], data[i]['team'], data[i]['efficiency']))
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i + 1]['player'], data[i + 1]['team'], data[i + 1]['efficiency']))
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i + 2]['player'], data[i + 2]['team'], data[i + 2]['efficiency']))
            break   # rompi il ciclo
    
    # print 
    print("\n\n-- ATTACCANTI PIU' EFFICACI --\n")
    print('| {:20} | {:17} | {:10} |\n'.format('Nome', 'Squadra', 'Efficienza'))

    for i in range(len(data)): # sempre i che aumenta
        if data[i]['position'] == 'FW': # se la posizione del giocatore è uguale a FW
            # printa con format i 3 giocatori più forti
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i]['player'], data[i]['team'], data[i]['efficiency']))
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i + 1]['player'], data[i + 1]['team'], data[i + 1]['efficiency']))
            print('| {:20} | {:17} | {:10.3f} |'.format(data[i + 2]['player'], data[i + 2]['team'], data[i + 2]['efficiency']))
            break # esci dal ciclo

# funzione panalizzare età media di un team
def ageAnalysis(data):
    teamAge = {} # crea dizionario teamage
    for d in data:  # per giocatore in data 
        key = d['team'] # assegna a key il team dei giocatori
        try: # prova
            teamAge[key].append(d['birth_year']) # aggiungi al diozario team, sotto chiave key(team) gli elemeti compleanno
        except KeyError: # errore se la chiave non esiste già allora
            teamAge[key] = [d['birth_year']] # Crea al diz, il team (chiave), con il compleanno del giocatore

    for k in teamAge: # per tutti i team nel diz 
        for i in range(len(teamAge[k])): # per i cha va da 0 a quanti giocatori nel team
            teamAge[k][i] = 2024 - teamAge[k][i] # coalcola età ci ciascun giocatore
        # calcolo età media ed assegna al team
        teamAge[k] = sum(teamAge[k]) / len(teamAge[k]) # somma tutti età di tutti i giocatori del team dividendo per quanti sono
    
    # ordina dizionario dei team in base alla età media
    teamAge = sorted(teamAge.items(), key = lambda x: x[1])  # ordina oggeit team, in base alla funzione lamba, che prende l'età

    # print con fomrat i 3 team con età media più bassa
    print("\n\n-- ETA' MEDIA PIU' BASSA --\n")
    for i in range(3):
        print("{} con {:0.2f} anni".format(teamAge[i][0], teamAge[i][1]))

# funzione per
def teamEffAnalysis(data):
    # ordina lista data
    data = sorted(data, key = lambda x: x['efficiency'], reverse = True) # giocatori in base efficenza, descrescente
    data = sorted(data, key = lambda x: x['team'])  # oridna di nuovo ma in base al team 
    
    teamEff = {} # dizzionario per l'efficenza dei team

    for d in data: # itera tutti i giocatori
        key = d['team'] # assegna come chaive il team 
        try: # prova
            if len(teamEff[key]) < 3: # se l'efficenza del team è minore di 3
                teamEff[key].append(d['efficiency']) # Se il team esiste già aggiunti l'efficenza del giocatore
        except KeyError: # Se la chiave non esiste
            teamEff[key] = [d['efficiency']] # aggiunge al diz con chaive team l'efficenza del giocatore

    for k in teamEff: # per tutti i team nel diz team
        teamEff[k] = sum(teamEff[k]) # asssegna e calcola la somma complesssiva della eficenza dei giocatori

    # ordina team in base alla efficenza 
    teamEff = sorted(teamEff.items(), reverse = True) # in modo decrescente

    print("\n\n-- NAZIONALI PIU' EFFICACI --\n")
    # print con fomrat i 3 team più forti
    for i in range(3):
        print('{} con efficacia {:0.2f}'.format(teamEff[i][0], teamEff[i][1]))

# Ordine esecuzione funzioni create.
def main():
    stats = fileRead('player_stats.csv') # Assegno  stats il file player_stats.csv
    effAnalysis(stats)
    ageAnalysis(stats)
    teamEffAnalysis(stats)
    print()

# inizio
if __name__ == "__main__":
    main()