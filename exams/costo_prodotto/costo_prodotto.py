import os

# Creo dizzionario 1, usando le inforomazioni in exchange.txt
def crea_diz1():
    diz1 ={}    # Varibile dizionario 1
    try:        # Prova, gestione errore 
        f = open("exchange.txt", "r")       # Apro il file, in modalità  lettura
        for line in f:                      # Fai per una riga alla volta, per tutte le righe nel file f. 
            valuta, unita = line.split()    # Dividi la riga in spazi e assenga ciò che ce prima dello spazzio a valuta e dopo a unita
            diz1[valuta] ={                 # Aggingi al diz1 le varbili con valuta come chiave.
                "unita": float(unita)
            }
        f.close()                           # Chiudo il file
    except FileNotFoundError as e:        # Se non trova il file allora:
        print(f"File non trovato: {e.filename}")
    except OSError:                       # Qualsiasi altro tipo di errore:
        print("Problema file exchange.")
    return diz1     # ritona al main il dizionario creato

# Creo dizzionario 1, usando le inforomazioni in prodotto.txt
def crea_diz2():
    diz2 ={} # varibile dizionario 2
    
    name = input("Inserire nome del prodotto: ").replace(" ", "") # Prendo input nome dal utente, senza spazi
    name = name + ".txt"                        # Aggiungo a nome .txt per renderlo un nome da assegnare a un file
    os.rename("prodotto.txt", name)             # Rinomino file prodotto.txt in name.txt                   

    try: # gestione errori
        f = open(name, "r")                     # apro file 
        for line in f:                          # per ogni riga del file
            paese, valuta, prezzo = line.split(";") # Estrae paese, valuta, prezzo dalla riga usando ; come separatore
            diz2[valuta] ={                     # aggiungo dati al dizionario 2 con valuta come chiave.
                "paese": str(paese),
                "prezzo": float(prezzo)
            }
        f.close()   # chiudo file 
    except FileNotFoundError as e:                  # Errori
        print(f"File non trovato: {e.filename}")
    except OSError:
        print("Problema file prodotto.")
    os.rename(name, "prodotto.txt")                 # Rinomino file name.txt in prodotto.txt  
    return diz2

# Unisco i 2 dizionari
def crea_diz(diz1, diz2):
    diz = {} # varibile diz

    # Itera attraverso gli elementi del primo dizionario
    for valuta, dati1 in diz1.items():  # per tutti le chaivi e per tutti i dati di ogni chaive degli elementi del dizionario 1
        # Aaggiungi al diz, i dati di diz1 con la stessa chiave.
        diz[valuta] = {"valuta": valuta, **dati1} # *leggi sotto* 
    # Itera attraverso gli elementi del secondo dizionario
    for valuta, dati2 in diz2.items(): # per tutti le chaivi e per tutti i dati di ogni chaive degli elementi del dizionario 2
        if valuta in diz: # c# Verifica se la valuta è già presente nel dizionario combinato
            diz[valuta].update(dati2)  # Se presente, aggiorna/aggiunge i dati associati alla valuta con quelli del dizionario 2

    if "EUR" in diz:                    # se esite chiave "EUR" nel diz 
        diz["EUR"]["unita"] = 1.0       # gli assegno unita 1

    rimuovere = [] # lista cche conterra chaivi da rimuovere, se non complete
    for valuta, dati in diz.items():    # ciclo per ogni chiave, e ciclo per tutti i dati di ogni chiave contenuta nel diz
        # Se almeno un dato fra unita o prezzo o paese è nullo, cioè non contine dati/informazioni 
        if "unita" not in dati or "prezzo" not in dati or "paese" not in dati:
            rimuovere.append(valuta)        # Aggiungo alla lista, la chiave da togliere
    for chiave in rimuovere:    # per tutte le chiavi nella lista rimuovere 
        del diz[chiave]         # elimina dal dizionario la chaive con i suoi dati.
    return diz  # ritorno il dizionario al main

# Calcolo prezzo in euro
def valuta(diz):
    for valuta in diz: # per tutte le chaivi nel diz 
        diz[valuta]["euro"] = diz[valuta]["unita"] * diz[valuta]["prezzo"] # Calcolo e aggiungo il prezzo in euro al diz
    return diz          # ritorno al main diz aggiornato

# Trovo e stampo dove il prezzo è minore 
def prezzo_min(diz):
    minimo = min(diz.values(), key=lambda dati: dati["euro"])   # *Leggi sotto*
    paese_min = minimo["paese"] # estrae il valore "paese" associato alla chiave, con all'interno l'elemento minimo trovato.
    # printo i risultati
    print(f"Il paese dove il prodotto costa meno è: {paese_min}")
    print(f"Prezzo in Euro: {int(minimo['euro'])}")
    return

# main, per avere un oridne di esecuzione di tutte le funzioni.
def main():
    diz1 = crea_diz1() 
    diz2 = crea_diz2()
    diz = crea_diz(diz1, diz2)
    diz = valuta(diz)
    prezzo_min(diz)

# Inzia qua, chiamando il main.
if __name__ == "__main__":
    main()

'''                                                 Approfondimenti:
1) diz[valuta] = {"valuta": valuta, **dati1}
    - diz[valuta]
        Crea/aggiunge nel dizionario un nuov elemnto, con chiave valuta. (Se esiste già, verrà sovrascritta.)
    - "valuta": valuta
        Crea una chiave "valuta" nel nuovo dizionario con il valore della variabile valuta. (che abbimao utilizzato nel diz1)
    - **dati1
        Utilizza l'operatore ** per scomporre i dati associati (dato: chiave e valore associato), per aggiungerli tutti nel diz.
     

2) minimo = min(diz.values(), key=lambda dati: dati["euro"])
    - minimo 
        Assegna a minimo
    - min()
        Funzione min per trovare il valore minimo tra i valori
    - diz.values(): 
        Restituisce una vista degli valori associati nel dizionario diz.
    - key=lambda dati: dati["euro"]:
        - key = 
            definisce alla funzione min come un criterio di ordinamento.
        - lambda dati: dati["euro"]
            - lamba dati:
                funzione anonima in linea, che prende un argomento dati.
            -  dati["euro"]
                e restituisce il valore associato alla chiave "euro" di quel dato elemento.
'''