from math import *
from collections import defaultdict

def crea_diz1():
    diz1 = {}
    try: 
        f = open("bambini.csv", "r")
        for line in f: 
            cognome, nome, regalo, provincia = line.split(",")
            diz1[cognome] = {
                "nome": nome,
                "regalo": regalo,
                "provincia": provincia
            }
        f.close()
    except FileNotFoundError as e:
        print(f"Il File non trovato: {e.filename}")
    except OSError:
        print("Errore")
    return diz1

def crea_diz2():
    diz2 = {}
    try: 
        f = open("province.csv", "r")
        next(f)
        for line in f: 
            id, id_regione, codice_citta_metropolitana, nome, sigla, latitudine, longitudine = line.split(",")
            
            diz2[sigla] = {
                "longitudine": float(longitudine),
                "latitudine": float(latitudine),
            }
        f.close()
    except FileNotFoundError as e:
        print(f"Il File non trovato: {e.filename}")
    except OSError:
        print("Errore")
    return diz2

def crea_diz3(diz1):
    bambini = defaultdict(list)

    for bambino, dati in diz1.items():
        provincia = dati["provincia"]
        bambini[provincia].append(bambino)

    return bambini

def distanza_polo(diz2):
    diz2 = sorted(diz2.items(), key=lambda x: float(x[1]['latitudine']))
    return diz2

def calcola_distanza(lat_a, long_a, lat_b, long_b):
    R = 6731  # Raggio terrestre in km
    lat_a = radians(lat_a)
    long_a = radians(long_a)
    lat_b = radians(lat_b)
    long_b = radians(long_b)
    delta_lat = lat_b - lat_a
    delta_long = long_b - long_a
    altezza = sin(delta_lat / 2)**2 + cos(lat_a)*cos(lat_b)*sin(delta_long / 2)**2
    distanza = 2*R*asin(sqrt(altezza))
    return distanza

def trova_vicino(diz2):
    distanze = {}
    for sigla1, coordinate1 in diz2:
        for sigla2, coordinate2 in diz2:
            if sigla1 != sigla2:
                distanza = calcola_distanza(coordinate1["latitudine"], coordinate1["longitudine"], coordinate2["latitudine"], coordinate2["longitudine"])
                distanze[sigla1, sigla2] = distanza

    # Ordina le province in base alla distanza minima dal punto di riferimento.
    provincia_ordinata = []
    while diz2:
    # Trova la coppia di province con la distanza minima.
        minima_distanza = float("inf")
        coppia_minima = None
        for coppia, distanza in distanze.items():
            if distanza < minima_distanza:
                minima_distanza = distanza
                coppia_minima = coppia

    # Rimuovi la coppia di province dal dizionario delle distanze minime.
    del distanze[coppia_minima]

    # Aggiungi la provincia più vicina alla lista ordinata.
    provincia_ordinata.append(coppia_minima[0])

def print1(diz1, diz2, diz3):
    for sigla in diz2.keys():
        nomi = diz3[sigla]
        for nome in nomi:
            if nome in diz1:
                print(f"Nome: {nome}")
                print(f"Informazioni: {diz1[nome]}")
                print()

def main():
    diz1 = crea_diz1()
    diz2 = crea_diz2()
    diz3 = crea_diz3(diz1)
    diz2 = distanza_polo(diz2)
    diz2 = trova_vicino(diz2)
    print1(diz1, diz2, diz3)
    
if __name__ == "__main__":
    main()