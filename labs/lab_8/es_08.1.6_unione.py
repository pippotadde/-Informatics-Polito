def merge_sorted(a, b):
    i, j = 0, 0 # imposto i e j a 0
    d = []      # creao lista d vuota

    while i < len(a) and j < len(b):    # ripeti finchè i è piu piccolo della lunghezza lista a e j per la lista b
        if a[i] < b[j]:                     # se elemnto in lista a posizione i e minore elemnto in lista b posizione j
            d.append(a[i])                      # aggiungi elemnto in lista a posizione i alla lista d
            i += 1
        else:
            d.append(b[j])                      # altrimenit aggiungi elemnto in lista b posizione j alla lista d
            j += 1

    # agggiungi alla lista d ciò che rimane delle 2 liste (una sarà vuota)
    d += a[i:]
    d += b[j:]

    print(d)



def main():
    # 2 lsite iniziali
    a = [1, 4, 9, 16]
    b = [4, 7, 9, 9, 11]

    # mando liste alla funzione
    merge_sorted(a, b)

if __name__ == "__main__":
    main()
    
