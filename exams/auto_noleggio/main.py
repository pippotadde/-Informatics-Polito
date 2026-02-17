def aggiorna_prenotazione(diz, giorni, prenotazione):
    for chiave, valore in diz.items():
        if chiave == prenotazione:
           for g in giorni:
                if 0 <= g < len(valore[2]):
                    valore[2][g] = "A"
    print("Prenotazione avvenuta con successo.")             
    return diz

def stampa(diz):
    ok = False
    if not diz:
        print("Non ci sono macchine disponibili.")
        return None
    else:
        print("Le macchine disponbili sono:")
        count = 0
        while ok == False:
            try:
                for chiave, valore in diz.items():
                    print(f"{count}) {chiave}, calore {valore[1]}")
                    count += 1
                prenotazione = int(input("Quale vuoi prenotare?: "))
                chiavi = list(diz.keys())
                key = chiavi[prenotazione]
                return key
            except ValueError:
                print(f"Errore inserire numeri da 1 a {len(diz)} ")

def selezione(diz, categoria, giorni):
    categorie = [(1, "utilitaria"), (2, "media"), (3, "lusso"), (4, "sportiva"), (5, "furgone")]
    diz_copia = diz.copy()
    for cat in categorie:
        if categoria == cat[0]:
            categoria = cat[1]
            break
    for chiave, valore in diz.items():
        if categoria == valore[0]:
            for g in giorni:
                for i in range(len(valore[2])):
                    if g == i:
                        if valore[2][i] == "L":
                            break
                        else: 
                            if chiave in diz_copia:
                                diz_copia.pop(chiave)
        else: 
            diz_copia.pop(chiave)
    return diz_copia

def presa_input():
    ok =  False
    print(" - Informazioni macchina - ")
    print("Categoria,Marca,Modello,Colore,Lunedì,Martedì,Mercoledì,Giovedì,Venerdì,Sabato,Domenica")
    while ok == False:
        try:
            print("Inserire numero categoria macchina: ")
            print("1 - utilitaria")
            print("2 - media")
            print("3 - lusso")
            print("4 - sportiva")
            print("5 - furgone")
            categoria = int(input("Inserire categoria: "))
            if 1 <= categoria <= 5:
                ok = True
            else:
                print("Errore: inserire un numero da 1 a 5")
        except ValueError:
            print("Errore inserire numero da 1 a 5 ")
    ok = False
    giorni = []
    while ok == False:
        try:
            g = input("Inserire giorni (sapare da spazio): ")
            print("1 - Lunedi")
            print("2 - Martedi")
            print("3 - Mercoliedi")
            print("4 - Giovedi")
            print("5 - Vernerdi")
            print("6 - Sabato")
            print("7 - Domenica")
            for giorno in g:
                if giorno == " ":
                    continue
                else:
                    giorno = int(giorno)
                if 1 <= giorno <= 7:
                    giorni.append(giorno)
                else:
                    print("Errore: separare numeri da spazio.")
                    ok = False
                    break
            if len(giorni) > 0:
                ok = True
        except ValueError:
            print("Errore inserire numeri da 1 a 7 ")
    return categoria, giorni

def crea_diz():
    diz = {}
    try:
        with open("auto.csv", "r") as f:
            for line in f:
                line = line.strip().split(",")
                auto = line[1] + " " +  line[2]
                disponibilita = line[4:]
                diz[auto] = [line[0], line[3], disponibilita]
    except OSError as e:
        raise OSError(f"Errore nel file {e.filename}")
    return diz

def main():
    print()
    diz = crea_diz()
    categoria, giorni = presa_input()
    diz2 = selezione(diz, categoria, giorni)
    prenotazione = stampa(diz2)
    if prenotazione:
        diz = aggiorna_prenotazione(diz, giorni, prenotazione)
    
if __name__ == "__main__":
    main()