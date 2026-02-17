def scelta_giocatori(diz, ruolo, budget, numero, diz_mio, budget_restante):
    print()
    eliminare = []
    budget += budget_restante
    count = 0
    diz = dict(sorted(diz.items(), key = lambda valore: valore[1][1], reverse = True))
    print(f"{ruolo}: ", end=" ")
    for key, valore in diz.items():
        if count == numero:
            return diz, diz_mio, budget
        elif valore[0] == ruolo:
            if valore[1] <= budget:
                if (numero - (count + 1)) <= (budget - valore[1]):
                    budget -= valore[1]
                    print(f"{key} {valore[1]}", end=" ")
                    diz_mio[key] = [valore[0], valore[1]]
                    eliminare.append(key)
                    count += 1
    for key in eliminare:
        diz.pop(key)
    return diz, diz_mio, budget
 
def crea_diz_giocatori():
    diz = {}
    try:
        with open("fantacalcio.txt", "r") as f:
            for line in f:
                line = line.strip().split(",")
                if len(line) != 4:
                    raise ("Errore nel file")
                else:
                    nome = line[0]
                    ruolo = line[2].strip()
                    prezzo = int(line[3])
                    if prezzo < 0:
                        raise (f"Errore nel file")
                    diz[nome] = [ruolo, prezzo]
    except OSError as e:
        raise (f"Errore nel file {e.filename}")
    return diz

def main():
    diz_mio = {}
    budget_restante = 0
    diz_giocatori = crea_diz_giocatori()
    diz_squdra = {
        "portiere": [20, 3],
        "difensore": [40, 8],
        "centrocampista": [80, 8],
        "attaccante": [120, 6]
    }
    for key, valore in diz_squdra.items():
        ruolo = key
        budget = valore[0]
        numero = valore[1]
        diz_giocatori, diz_mio, budget_restante = scelta_giocatori(diz_giocatori, ruolo, budget, numero, diz_mio, budget_restante)

if __name__ ==  "__main__":
    main()