# input utente anno
ANNO = int(input("Inserire un anno: "))

# continua a chiedere l'anno finche non è superiore a 1952
while ANNO <= 1592:
    ANNO = int(input("Inserire un anno, dopo il 1952: "))

if ANNO % 400 == 0: # Se anno diviso 400 da resto 0 allora è bisestile 
    print(ANNO, " è bisestile")
elif ANNO % 100 == 0: # Se anno diviso 100 da resto 0 allora non è bisestile 
    print(ANNO, " non è bisestile")
elif ANNO % 4 == 0: # Se anno diviso 4 da resto 0 allora è bisestile
    print(ANNO, " è bisestile")
else: # altri casi non è bisestile
    print(ANNO, " non è bisestile")