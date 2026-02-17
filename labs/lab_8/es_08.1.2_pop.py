# lista iniziale
lista = [1, 7, 9, 3, 0, 4] 

print(f"Lista prima: {lista}")

# inserisci in lista in posione 0, l0ultimo elemento della lista, nel frattempo elimina l'ultimo elemeto della lista
lista.insert(0, lista.pop(-1))

print(f"Lista ora: {lista}")
