# Funzione spettro magnetico
def spettro_elettromagnetico(frequenza):
    while True: # Impone che la frequenza sia un numero
        try:
            valore_numerico = float(frequenza)
            break
        except ValueError:
            return "Input non valido. Inserisci una frequenza valida in notazione scientifica."
    
    # Dizionario con i valori dello spettro elettromagnetico
    spettro = {     #Composto da: parte - min_val - max_val (dfinito nel parte nel cilco)
        "radio": (1e3, 1e9),                      
        "microonde": (1e9, 3e11),
        "infrarosso": (3e11, 4e14),
        "luce visibile": (4e14, 7.5e14),
        "ultravioletto": (7.5e14, 3e16),
        "raggi X": (3e16, 3e19),
        "raggi gamma": (3e19, 1e24)
    }

    # Verifica in quale parte dello spettro si trova la frequenza
    for parte, (min_val, max_val) in spettro.items(): # Ciclo che per ogni 'parte' dello spettro prende i min_val e max_val nel dizzionario spettro. 
        if min_val <= valore_numerico < max_val: # Verifica fino a quando tra min_val e max_val si trova il numero
            return f"La frequenza {frequenza} corrisponde alla parte dello spettro elettromagnetico: {parte}." # Se si ritorna alla funziona la stringa con la 'parte' in cui si trova 
    # Se il valore non è nello spettro ritorna stringa
    return "La frequenza non rientra in nessuna parte nota dello spettro elettromagnetico."

# Input
input_frequenza = input("Inserisci una frequenza in notazione scientifica (ad esempio, 3e14): ")

# Assegna e stampa "la chiamata alla funzione" per ottenere il risultato
risultato = spettro_elettromagnetico(input_frequenza)
print(risultato)