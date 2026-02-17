stringa = input("Inserire stringa da analizzare: ")[::-1] # [::-1] inverstisce la stringa
# definizione variabile
maiuscole = ""
# Stampa stringa
print("La stringa al contraio: ", stringa)
# Scorre la stringa invertita carattere per carattere 
for i in range(len(stringa)): #
    carattere = stringa[i] # Prendi un carattere numero i dalla stringa 
    # Se carattere maiscolo salva carattere in maiscuole
    if carattere.isupper():
        maiuscole += carattere
# Stampa maiuscoile
print("Soltanto le maiuscole al contraio: ", maiuscole)