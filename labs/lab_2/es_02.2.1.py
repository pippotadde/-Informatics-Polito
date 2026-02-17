# Chiediamo all'utente di inserire una stringa
stringa = input("Inserisci una stringa: ")

# Estrapoliamo gli ultimi tre caratteri dalla stringa
carattere_1, carattere_2, carattere_3 = stringa[-1], stringa[-2], stringa[-3]

# Stampiamo il primo, secondo e terzo carattere, seguiti da "..." e gli ultimi tre caratteri
print(stringa[0], stringa[1], stringa[2], "...", carattere_3, carattere_2, carattere_1)
