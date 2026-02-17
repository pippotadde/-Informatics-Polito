import random

def stampa(attuale, count):
    print(f"movitmento {count}: {attuale}")

def percorso(visitare, muro, attuale, finale):
    visitate = []
    count = 0
    v = 0
    while attuale != finale:
        ok = False
        while ok == False:
            scelta = random.randint(0, 1)
            if scelta == 0:
                nuova = (attuale[0] + random.randint(-1, 1), attuale[1])
            elif scelta == 1:
                nuova = (attuale[0], attuale[1] + random.randint(-1, 1))
            if nuova in muro:
                ok = False
            elif nuova in visitate:
                ok = False
            elif nuova in visitare:
                ok = True
                v = 0
            else:
                ok = False
                if v < len(visitate):
                    v += 1
                    attuale = visitate[-v]
        attuale = nuova
        count += 1
        visitate.append(attuale)
        stampa(attuale, count)

def crea_liste():
    muro = []
    visitare = []
    try:
        with open("labirinto.txt", "r") as f:
            riga = f.readline().strip().split(",")
            iniziale = (int(riga[0]), int(riga[1]))
            riga = f.readline().strip().split(",")
            finale = (int(riga[0]), int(riga[1]))
            for y, riga in enumerate(f):
                for x, line in enumerate(riga):
                    for colonna in line:
                        x = x + 1
                        coordinata = (y, x)
                        if colonna == "X":
                            muro.append(coordinata)
                        elif colonna == " ":
                            visitare.append(coordinata)
    except (OSError, ValueError) as e:
        if isinstance(e, OSError):
            raise OSError(f"Errore nel file {e.filename}")
        elif isinstance(e, ValueError):
            raise ValueError("Errore conversione interi")
    return visitare, muro, iniziale, finale

def main():
    visitare, muro, iniziale, finale= crea_liste()
    print(f"posizione iniziale: {iniziale}")
    percorso(visitare, muro, iniziale, finale)
if __name__ == "__main__":
    main()