def es(lista_a, lista_b):
    for i, value in enumerate(lista_b):
        if value == max(lista_b):
            print(f"{lista_a[i]}: {'*' * 40}")
        else:
            x = round((40 * abs(value)) / max(lista_b))
            print(f"{lista_a[i]}: {'*' * x}")

def main():
    lista_a = []
    lista_b = []
    while True:
        v = input("Interrompere con spazio. Inserire valore: ").split()
        if not v or v[0] == " ":
            break
        try:
            a = str(v[0])
            b = int(v[1])
            lista_a.append(a)
            lista_b.append(b)
        except (ValueError, IndexError):
            print("Inserire un valore valido.")

    es(lista_a, lista_b)

if __name__ == "__main__":
    main()
