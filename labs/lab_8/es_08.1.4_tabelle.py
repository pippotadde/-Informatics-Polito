def tabella1(n, m):
    riga = " 0 " * m
    for i in range(n):
        print(riga)

def tabella2(n, m):
    tabella = []

    for i in range(n):
        riga = []

        for j in range(m):
            # Alternare 0 e 1 sulla scacchiera
            valore = (i + j) % 2
            riga.append(valore)

        tabella.append(riga)

    for riga in tabella:
        print(riga)

# non ho capito la differnza con la tabella precendete quindi
def tabella3(n, m): 
    tabella2(n, m)

def tabella4(n, m):
    a = a

def tabella5(n, m):
    a = a

def main():
    # presa input
    n = int(input("numero righe: "))
    m = int(input("numero colonne: "))

    # funzioni
    tabella1(n, m)     # chaima per eseguire funzione, mandandoli le due varibili n, m
    print()             #stampa linea vuota
    tabella2(n, m)
    print()
    tabella3(n, m)
    print()
    tabella4(n, m)
    print()
    tabella5(n, m)


if __name__ == "__main__":
    main()