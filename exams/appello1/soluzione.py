import csv
from math import sqrt

'''
Commento aggiuntivo
questa soluzione Ã¨ didattica, i.e., ha la finalitÃ  di essere compresa
non Ã¨ richiesto commentare estensivamente durante l'esame

-> la leggibilitÃ  del codice Ã¨ apprezzata
'''

DESERT_LENGTH = 500

def read_survivors() -> list[dict]:
    survivors = []
    # con with posso evitare di dover chiudere il file manualmente
    with open('survivors.txt', mode='r', encoding='utf-8') as f:
        f.readline()
        for line in f:
            campi = line.strip().split(",")
            # salvo i campi che mi servono -> speed * endurance
            survivor = {
                'id': campi[0],
                'coords': (int(campi[1]),int(campi[2])),
                'kms': float(campi[3]) * float(campi[4])
            }
            survivors.append(survivor)

    return survivors


def read_desert() -> list[tuple]:
    oasis = []
    with open('desert.csv', mode='r', encoding='utf-8') as f:
        fr = csv.reader(f)
        # salvo solo le oasi, le altre non mi interessano
        for line in fr:
            if line[2] == 'oasis':
                oasis.append((int(line[0]), int(line[1])))

    return oasis


def distance_to_oasis(oas : tuple, survivor : dict) -> float:
    '''
    Calcola la distanza euclidea tra il sopravvissuto e l'oasi
    '''
    x_diff = oas[0] - survivor['coords'][0]
    y_diff = oas[1] - survivor['coords'][1]
    return sqrt(x_diff ** 2 + y_diff ** 2)


def check_if_escaped(survivor : dict) -> bool:
    '''
    Controlla se il sopravvissuto si trova a meno di 'kms' km 
    dal lato piÃ¹ vicino del deserto
    '''
    distanza_dal_bordo_min = min(
        DESERT_LENGTH-survivor['coords'][0], # east
        DESERT_LENGTH-survivor['coords'][1], # north
        survivor['coords'][0], # west
        survivor['coords'][1] # south
    ) 
    return distanza_dal_bordo_min <= survivor['kms']


def new_oasis_reachable(survivor : dict, oasis: list[tuple]) -> bool:
    '''
    Restituisce True se il sopravvissuto Ã¨ riuscito a raggiungere un'oasi
    '''
    # inizializzo la distanza minima con la distanza massima percorribile
    min_dist = survivor['kms']
    oasi_trovata = False

    # cerco l'oasi piÃ¹ vicina che sia raggiungibile e mai stata visitata
    for oas in oasis:
        if oas not in survivor['visited']:
            oas_dist = distance_to_oasis(oas, survivor)
            # vale anche per il caso particolare oas_dist == max raggio survivor
            if oas_dist <= min_dist:
                oasi_trovata = True # segno di aver trovato una soluzione valida
                min_oas = oas # salvo le coordinate della soluzione
                min_dist = oas_dist # aggiorno distanza minima

    if oasi_trovata is True:
        # aggiorna la posizione eaggiunge l'oasi visitata 
        # alla lista delle oasis visitate per evitare di tornarci
        survivor['coords'] = min_oas # nota: min oas esiste in quanto oasi_trovata Ã¨ True
        survivor['visited'].append(min_oas)
    return oasi_trovata


def emulate_survival(survivor : dict, oasis : list[tuple]) -> bool:
    # inizializza i campi di interesse per la simulazione
    survivor['escaped'] = False
    survivor['alive'] = True
    survivor['visited'] = []
    # inizia la simulazione, continua finchÃ© il sopravvissuto Ã¨ vivo e non Ã¨ riuscito a fuggire
    while survivor['alive'] is True and survivor['escaped'] is False:
        # controlla se il sopravvissuto Ã¨ riuscito a fuggire -> interrompo simulazione
        survivor['escaped'] = check_if_escaped(survivor)
        if survivor['escaped'] is False:
            # controlla se il sopravvissuto Ã¨ riuscito a raggiungere un'oasi
            if new_oasis_reachable(survivor, oasis) is False:
                # se non Ã¨ riuscito a raggiungere un'oasi, Ã¨ morto -> interrompo simulazione
                survivor['alive'] = False

    return survivor['alive']


def main():
    # leggo files senza gestire gli errori in quanto la consegna specifica 
    # la loro correttezza ed esistenza
    survivors = read_survivors()
    oasis = read_desert()
    
    # simula la sopravvivenza di ogni sopravvissuto
    # e conta quanti sono sopravvissuti
    count_sopravvissuti = 0
    for survivor in survivors:
        if emulate_survival(survivor, oasis) is True:
            count_sopravvissuti += 1

    # calcolo e stampo percentuale sopravvissuti
    print(f"Sopravvissuti: {100 * count_sopravvissuti / len(survivors):.2f}%\n")

    # stampo le coordinate per la ricerca delle salme
    print("Recupero salme esploratori")
    for survivor in survivors:
        if survivor['alive'] is False:
            print(f"<{survivor['id']}>: {survivor['coords']}")

    return


main()