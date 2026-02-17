def marge(a, b):
    # lista vuota
    c = []
    # varabile contatore
    i = 0
    while i < len(a) and i < len(b):    # finche i è piu piccolo della quantità degli elementi sia della lsita a e b
        c.append(a[i])                      # aggiungi alla lista c il valore nella posizion i di a
        c.append(b[i])                      # aggiungi alla lista c il valore nella posizion i di b
        i += 1                              # aumenta i di 1

    if i < len(a):                      # se i è piu piccolo di a 
        c.extend(a[i:])                     # aggiungi a c tutto ciò della lsita a che ce dopo l'elemento in posizioni i 
    elif i < len(b):                    # altrimneti se i è piu piccolo di b
        c.extend(b[i:])                      # aggiungi a c tutto ciò della lsita a che ce dopo l'elemento in posizioni i
    
    print(c)                            # stampa lista c
    return 

def main():
    # liste di partenze 
    a = [1, 4, 9, 16]
    b = [9, 7, 4, 9, 11]

    # mando le liste alla funzione
    marge(a, b) 

if __name__ == "__main__":
    main()