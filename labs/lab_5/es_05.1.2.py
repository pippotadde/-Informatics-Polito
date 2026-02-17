nome = str(input("Inserire nome nazione in francese: "))

vocali = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
lista1 = ["le Belize", "le Cambodge", "le Mexique", "le Mozambique", "le Zaïre", "le Zimbabwe"]
lista2 = ["Etats-Unis", "Pays-Bas"]
m_f = True

if nome in lista1:
    m_f = True
elif nome[-1] == "e":
    m_f = False
else:
    m_f = True

if nome in lista2:
    print("Les ", nome)
elif nome[0] in vocali: 
    print("L' ", nome)
elif m_f == True:
    print("La ", nome)
elif m_f == False:
    print("Le ", nome)
