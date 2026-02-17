import os

def controllo(nomeGate, netOutput, diz):
    if diz == {}:
        return True
    for ch, valori in diz.items():
        net = valori.get("netOutput")
        if netOutput == net:
            print(f"riga {nomeGate[1:]}: Net collegata a più output ({netOutput})")
            return False
    return True

def crea_diz_ed_errori(name):
    diz = {}
    count = 0
    noti1 = ["not", "buf"]
    noti2 = ["and", "nand", "or", "nor", "xor", "xnor",]
    try:
        with open(name, "r", encoding="utf-8") as f:
            print("Rilevamento errori:")
            for l in f:
                line = l.strip().split(" ")
                tipoGate = line[0]
                nomeGate = line[1]
                if ((tipoGate in noti1) or (tipoGate in noti2)) and (len(line) >= 4):
                    netOutput = line[2]
                    netInput = line[3:]
                    if nomeGate in diz:
                        count += 1
                        print(f"riga {nomeGate[1:]}: Nome già utilizzato ({nomeGate})")
                    else:
                        if controllo(nomeGate, netOutput, diz): 
                            diz[nomeGate] = {
                                "tipoGate": tipoGate,
                                "netOutput": netOutput,
                                "netInput": netInput
                            }
                        else:
                            count += 1
                elif (len(line) <= 3):
                    count += 1
                    if len(line) == 3:
                        print(f"riga {nomeGate[1:]}: Numero di net non valido (solo output)")
                    if len(line) == 2:
                        print(f"riga {nomeGate[1:]}: Numero di net non valido (nè output, nè input)")
                elif (tipoGate not in noti1) or (tipoGate not in noti2):
                    count += 1
                    print(f"riga{nomeGate[1:]}: gate sconosciuto ({tipoGate})")
            print(f"{count} Errori.")
    except OSError as e:
        print(f"Errore in {e.filename}")
    return diz

def input_globali(diz):
    lista_input = []
    for ch, valori in diz.items():
        net = valori.get("netInput")
        for i in net:
            lista_input.append(i)
    iput = set(lista_input)
    lista_output = []
    for ch, valori in diz.items():
        net = valori.get("netOutput")
        lista_output.append(net)
    oput = set(lista_output)
    
    i_globali = []
    for i in iput:
        if i in oput:
            pass
        else:
            i_globali.append(i)
    print(f"Input globali: {len(i_globali)}")
    for i in i_globali:
        print(i)
    print()
    o_globali = []
    for o in oput:
        if o in iput:
            pass
        else:
            o_globali.append(o)
    print(f"Output globali: {len(o_globali)}")
    for o in o_globali:
        print(o)

def statistiche(diz):
    print(f"NUmeri di gate {len(diz)}")
    staz = {}
    for ch, valori in diz.items():
        tipo = valori.get("tipoGate")
        quanti = len(valori.get("netInput"))
        elemento = (tipo, quanti)
        if elemento in staz:
            staz[elemento] += 1
        else:
            staz[elemento] = 1
    for chiave, valore in staz.items():
        print(f"{valore} -> {chiave[0]} con {chiave[1]} input")

def nomee():
    ok = True
    while ok is True:
        nome = input("Inserire il nome file: ")
        if os.path.exists(nome):
            ok = False
        else:
            n = nome + ".txt"
            if os.path.exists(n):
                ok = False
                return n
            else:
                print(f"Il file '{nome}' non esiste.")
                print("Riporva.")
    return nome

def main():
    nome = nomee()
    print()
    diz = crea_diz_ed_errori(nome)
    print()
    input_globali(diz)
    print()
    statistiche(diz)

if __name__ == "__main__":
    main()