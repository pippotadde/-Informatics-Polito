def crea_diz():
    diz = {}
    try:
        with open("passegeri.txt", "r") as f:
            next(f)
            for line in f:
                nome, eta, sesso, origine, destinazione, numero_volo = line.strip("\n").split(",")
                diz[str(nome)] = {
                    "eta":  int(eta),
                    "sesso": str(sesso),
                    "origine": str(origine),
                    "destinazione": str(destinazione),
                    "numero_volo": str(numero_volo),
                }
    except FileExistsError or FileNotFoundError or OSError as e:
        print(f"Problema con il file {e.filename}")
    return diz 

def eta_media_origine(diz):
    informazioni = {}
    for ch, dati in diz.items():
        origine = dati.get("origine")
        eta = dati.get("eta")
        if origine in informazioni:
            informazioni[origine]["persone"] += 1
            informazioni[origine]["eta_complessiava"] += eta
        else: 
            informazioni[origine] = {
                "persone": 1,
                "eta_complessiava": eta,
                "eta_media": 0
            }
    passo2(informazioni)
    return()

def passo2(informazioni):
    for ch, dati in informazioni.items():
        persone = dati.get("persone")
        eta_complessiava = dati.get("eta_complessiava")
        eta_media = eta_complessiava / persone
        informazioni[ch]["eta_media"] = round(eta_media, 1)
    print("- Media dell'età per ciascuna origine ")
    informazioni_ordinate = sorted(informazioni.items(), key=lambda x: x[1]["eta_media"])
    for ch, dati in informazioni_ordinate:
        eta_media = dati.get("eta_media")
        print(f"    Origine: {ch}, Media età: {eta_media}")
    return()

def volo_popolare(diz):
    informazioni = {}
    for ch, dati in diz.items():
        numero_volo = dati.get("numero_volo")
        sesso = dati.get("sesso")
        if sesso == "M":
            if numero_volo in informazioni:
                informazioni[numero_volo]["count"] += 1
                informazioni[numero_volo]["maschi"] += 1
            else: 
                informazioni[numero_volo] = {
                    "count": 1,
                    "maschi": 1,
                    "femmine": 0
                }
        else:
            if numero_volo in informazioni:
                informazioni[numero_volo]["count"] += 1
                informazioni[numero_volo]["femmine"] += 1
            else: 
                informazioni[numero_volo] = {
                    "count": 1,
                    "maschi": 0,
                    "femmine": 1
                }
    ervolo = max(informazioni.items(), key=lambda x: x[1]["count"])[0]
    print()
    maschi = informazioni[ervolo]["maschi"]
    femmine = informazioni[ervolo]["femmine"]
    print(f"- Numero di volo più popolare: {ervolo}, Passeggeri M: {maschi} / F: {femmine}")

def main():
    print()
    print("Analisi dei passeggeri delle compagnie aeree:")
    print()
    diz = crea_diz()
    eta_media_origine(diz)
    volo_popolare(diz)
    print()

if __name__ == "__main__":
    main()