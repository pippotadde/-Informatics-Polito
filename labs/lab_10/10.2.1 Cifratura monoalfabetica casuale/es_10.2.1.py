# eleimna i doppioni dall 
def elimina_doppioni(chiave, chiave_abbreviata):
    for lettura in chiave:
        if lettura not in chiave_abbreviata:
            chiave_abbreviata.append(lettura)
    return ''.join(chiave_abbreviata)

def cripta(stringa, chiave_abbreviata):
    stringa_criptata=""
    alfabeto="abcdefghijklmnopqrstuvwxyz"
    for i in range(len(chiave_abbreviata)-1):
        for j in range (26):
            if chiave_abbreviata[i] != alfabeto[25-j]:
                chiave_abbreviata += alfabeto[25-j]
    for i in range(len(stringa)):
        for j in range(26):
            if stringa[i] == alfabeto[25-j]:
                stringa_criptata += chiave_abbreviata[j]
    print("Stringa criptata: ", stringa_criptata)

def main():
    # input
    stringa = input("Inserire stringa da criptare: ")
    chiave = input("Inserire chiave di criptaggio: ")
    chiave_abbreviata = []  # lista
    # funzioni
    elimina_doppioni(chiave, chiave_abbreviata)
    cripta(stringa, chiave_abbreviata)

if __name__ == "__main__":
    main()