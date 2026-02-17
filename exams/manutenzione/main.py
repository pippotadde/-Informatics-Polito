from datetime import datetime
DATA_FORMAT = "%d/%m/%Y"

def stampa(diz, data, parametro):
    data_formattata = data.strftime("%d/%m/%Y")
    if parametro == "a":
        print(f"Le operazioni data effettuata dopo il {data.strftime("%d/%m/%Y")}:")
    elif parametro == "p":
        print(f"Le operazioni data effettuata dopo il {data.strftime("%d/%m/%Y")}:")
    else: 
        raise("Errore")
    diz = dict(sorted(diz.items(), key = lambda valore: valore[0]))
    print()
    for key, valore in diz.items():
        print(f"{key} in data {valore[0].strftime("%d/%m/%Y")} al costo {valore[1]}")
    costoso = max(diz.items(), key = lambda valore: valore[1])
    print(f"La manutenzione più costosa da effetuare è il {costoso[0]} in data {costoso[1][0].strftime("%d/%m/%Y")} al costo {costoso[1][1]}")

def esegui(diz, data, parametro):
    diz_copia = diz.copy()
    for key, valore in diz.items():
        if parametro == "a" and valore[0] <= data:
            diz_copia.pop(key)
        elif parametro == "p" and valore[0] >= data:
            diz_copia.pop(key)
    return diz_copia

def indicazioni():
    try:
        with open("parametri.txt", "r") as f:
            line = f.readline().strip().split(",")
            data = datetime.strptime(line[0], DATA_FORMAT)
            parametro = line[1]
            if parametro not in ("a", "p"):
                raise ValueError("Errore: parametro non valido")    
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return data, parametro      

def crea_diz():
    diz = {}
    data_riferimento = datetime.strptime("1/1/2017", DATA_FORMAT)
    try:
        with open("manutenzione.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                nome = line[0]
                data = datetime.strptime(line[1], DATA_FORMAT)
                if data < data_riferimento:
                    raise ValueError("Errore: data non valido")
                costo = int(line[2])
                if costo > 0:
                    diz[nome] = (data, costo)
                else:
                    raise ValueError("Errore: costo non valido")
    except OSError as e:
        raise(f"Errore nel file {e.filename}")
    return diz

def main():
    diz = crea_diz()
    data, parametro = indicazioni()
    diz = esegui(diz, data, parametro)
    stampa(diz, data, parametro)

if __name__ == "__main__":
    main()