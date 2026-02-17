def same_set(a, b):
    if set(a) == set(b):            # se le due liste hanno gli stessi elementi
        return True                     # ritonra vero
    else:                           # altrimenti
        return False                    # ritonra falso

def main():
    # lista partenza
    a = [1, 4, 9, 16, 9, 7, 4, 9, 11]
    b = [11, 11, 7, 9, 16, 4, 1]

    if same_set(a, b):              # dipende se la funzione same set dara un rivultato positivo allora
        print("Le liste hanno gli stessi elementi.")
    else:                           # se nagativo
        print("Le liste non hanno gli stessi elementi, o l'ordine è diverso.")


if __name__ == "__main__":
    main()