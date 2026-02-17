# Input utente
parola = input('parola: ')

l = len(parola)+1 # Calcola la lunghezza della parola
lista = [] # Creazione lista

for u in range (1,l): # creo le sottostringhe
	for i in range(0,u):
		r = parola [i:u:]
		if r !=  '':
			lista.append(r)
			
lista.sort(key=len) # la ordino per lunghezza
l = len(lista)
for i in range(0,l): # la stampo come nella consegna
	print(lista[i])