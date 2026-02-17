import csv

def crea_diz():
    diz = {}
    try:
        with open("hashtags.csv", "r") as f:
            for line in f:
                line = line.strip("\n").split(" ")
                data = line[0]
                ora = line[1]
                tag = line[2:]
                diz[ora] = {
                    "data": str(data),
                    "tag": list(tag)
                }
    except OSError as e:
        print(f"Errore nel file {e.filename}")
    return diz

def tag_usati(diz):
    giorno1 = []
    giorno2 = []
    for ch, valore in diz.items():
        tags = valore.get("tag")
        data = valore.get("data")
        if data == "2023-06-01":
            for tag in tags:
                giorno1.append(tag)
        elif data == "2023-06-02":
            for tag in tags:
                giorno2.append(tag)
    tag_frequenza(giorno1, giorno2)
    
def tag_frequenza(giorno1, giorno2):
    diz1 = {}
    diz2 = {}
    for tag in giorno1:
        conteggio = giorno1.count(tag)
        diz1[tag] = {int(conteggio)}
    for tag in giorno2:
        conteggio = giorno2.count(tag)
        diz2[tag] = {int(conteggio)}
    confronto(diz1, diz2)

def confronto(diz1, diz2):
    ok = {}
    for ch1, valori1 in diz1.items():
        valori1 = next(iter(valori1)) 
        soglia = valori1 / 2
        soglia = soglia + valori1
        for ch2, valori2 in diz2.items():
            valori2 = next(iter(valori2)) 
            if (ch1 == ch2) and (valori2 >= soglia):
                percetuale = ((valori2 - valori1) / valori1) * 100
                ok[ch1] = round(percetuale)
                print()
    stampa(ok)

def stampa(ok):
    print("Hashtag in tendenza:")
    for ch, percentuale in ok.items():
        print(f"{ch}  con un incremento del {percentuale}%")

def main():
    print()
    diz = crea_diz()
    tag_usati(diz)
    print()

if __name__ == "__main__":
    main()