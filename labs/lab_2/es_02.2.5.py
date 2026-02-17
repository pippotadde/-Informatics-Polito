# Input dei numeri di matricola
matricola_1 = input("Inserire il primo numero di matricola: ")
matricola_2 = input("Inserire il secondo numero di matricola: ")

# Rimuovi il primo carattere da ciascun numero di matricola
matricola_1 = matricola_1[1:]
matricola_2 = matricola_2[1:]

# Confronto dei numeri di matricola e stampa dei risultati
if matricola_1 > matricola_2:
    print("Il numero matricola 1 è più grande:", matricola_1)
    print("Il numero matricola 2 è più piccolo:", matricola_2)
else:
    print("Il numero matricola 2 è più grande:", matricola_2)
    print("Il numero matricola 1 è più piccolo:", matricola_1)
