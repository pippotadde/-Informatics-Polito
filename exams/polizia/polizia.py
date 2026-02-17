def creazione_diz():
    diz = {}  # Creo un dizionario vuoto
    with open("presenze.txt", "r") as f:  # Apro il file "presenze.txt" in modalità lettura, assegnando il contenuto a 'f'
        for line in f:  # Per ogni riga in 'f'
            # Divido la riga utilizzando la virgola come delimitatore e assegno i valori alle variabili
            nome, numero, arrivo, partenza = line.split(",")
            diz[nome] = {
                "numero": int(numero),  # Assegno il numero convertito a intero
                "arrivo": int(arrivo),  # Assegno l'arrivo convertito a intero
                "partenza": int(partenza),  # Assegno la partenza convertita a intero
            }
    f.close()  # Chiudo il file
    return diz  # Ritorno il dizionario 'diz' alla funzione chiamante

def main():
    diz = creazione_diz()  # Assegno a 'diz' ciò che ritorna la funzione 'creazione_diz()'

    with open("sospetti.txt", "r") as f:  # Apro il file "sospetti.txt" in modalità lettura, assegnando il contenuto a 'f'
        for riga in f:  # Per ogni riga in 'f'
            sospetto = riga.strip()  # Rimuovo spazi e assegno lintera riga come stringa a 'sospetto' (importante che sia una stringa e non una lista)
            if sospetto in diz:  # Se la chiave 'sospetto' è presente nel dizionario 'diz'
                print(f"** Contatti del cliente: {sospetto} **")  # Stampo il sospetto
                contatti = []  # Creo una lista per i nomi delle persone che sono venute in contatto con il sospetto
                for persona in diz:  # Per ogni chiave (persona) nel dizionario
                    # Confronto le date di arrivo e partenza per verificare il contatto
                    if diz[persona]["arrivo"] <= diz[sospetto]["partenza"] and diz[persona]["partenza"] >= diz[sospetto]["arrivo"]:
                        # Aggiungo alla lista 'contatti' la persona e il numero corrispondente
                        contatti.append((persona, diz[persona]["numero"]))
                for contatto in contatti:  # Per ogni contatto nella lista
                    print(f"Contatto con {contatto[0]} {contatto[1]}")  # Stampo le informazioni sul contatto
    f.close()  # Chiudo il file

# Inizia dall'esecuzione della funzione 'main()' se il modulo è eseguito come programma principale
if __name__ == "__main__":
    main()
