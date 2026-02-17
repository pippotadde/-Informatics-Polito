import os
import csv
from collections import defaultdict

def nome_file():
    ok = True
    while ok is True:
        nome = input("Inserire il nome del file: ")
        if os.path.exists(nome):
            ok = False
        else:
            n = nome + ".csv"
            if os.path.exists(n):
                ok = False
                return n
            else:
                print(f"Il file '{nome}' non esiste.")
                print("Riprovare.")
    return nome

def crea_diz(nome_file):
    try:
        with open(nome_file, "r") as f:
            reader = csv.DictReader(f, delimiter=';')
            dati = defaultdict(lambda: defaultdict(list))
            for riga in reader:
                data_ora = riga["Data e Ora"].split()[0]
                for variabile, valore in riga.items():
                    if variabile != "Data e Ora":
                        dati[data_ora][variabile].append(float(valore))
    except (FileNotFoundError, OSError) as e:
        print(f"Errore durante l'apertura del file: {e}")
        return {}
    return dati

def calcola_statistiche(dati):
    statistiche = {}
    for data, valori in dati.items():
        statistiche[data] = {}
        for variabile, lista_valori in valori.items():
            media = sum(lista_valori) / len(lista_valori)
            massimo = max(lista_valori)
            minimo = min(lista_valori)
            moda = max(set(lista_valori), key=lista_valori.count)
            statistiche[data][variabile] = {
                "media": media,
                "massimo": massimo,
                "minimo": minimo,
                "moda": moda
            }
    return statistiche

def stampa_report(statistiche):
    print("Report meteorologico per la stazione di Torino")
    print()
    variabili = list(statistiche.values())[0].keys()
    print(f"{'Data':<30}", end="")
    for variabile in variabili:
        print(f"{variabile:>15}", end="")
    print()
    for data, valori in statistiche.items():
        print(data)
        for variabile, statistiche in valori.items():
            print(f"{'':<15}{variabile:<15}", end="")
            for tipo, valore in statistiche.items():
                print(f"{valore:>15.2f}", end="")
            print()

def main():
    file = nome_file()
    dati = crea_diz(file)
    statistiche = calcola_statistiche(dati)
    stampa_report(statistiche)

if __name__ == "__main__":
    main()
