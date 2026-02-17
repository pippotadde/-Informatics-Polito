import random   # imposto libraria comandi random
import math     # imposto libraria comandi math

#Inizializzo variabili
dist = []  # Lista per salvare tutte le distanze
distanza_media = 0 # Distanza media finale
pos = []   # Lista per salvare tutte le posizioni
posizione_media = 0  # Posizione media finale

for a in range(1000):  # Ripeti l'esperimento 1000 volte
    # Inizializzo variabili e coordinate iniziali
    cordinate = []
    x = 0       # nord e sud
    y = 0       # est e ovest
    z = 0       # (nord e sud) o (est e ovest)
    
    partenza = (x, y)       # Posizione partenza
    count = 0               # Conteggio volte che torna a posizione iniziale

    distanza_massima = 0  # Variabile per distanza massima dal punto centrale

    raggio = 0      # Variabile raggio
    distanta = 25   # Distanza prossimo incrocio

    for i in range (1, 101):  # Ciclo che ripete blocco istruzioni 100 volte (incroci) 
        z = random.randint(0, 1)  # z Selta a random fra 0 e 1. 
        if z == 0:  # se z == 0 allora l'ubriaco può andare a est o ovest 
            y1 = random.choice([-1, 1])  # y Selta a random tra -1 e 1. (est o ovest)
            y = y + (y1 * distanta)  # aggiungo scelta alle coordinate attuali
        if z == 1:  # se z == 1 allora l'ubriaco può andare a sud o nord  
            x1 = random.choice([-1, 1])  # x Selta a random tra -1 e 1. (sud o nord)
            x = x + (x1 * distanta)  # aggiungo scelta alle coordinate attuali

        if (x, y) == partenza:  # se cordinate sono uguali a partenza 
            count += 1  # allora incrementa count di 1

        # Calcola la distanza euclidea dal punto centrale
        distanza = math.sqrt(x**2 + y**2)

        # Aggiorna la distanza massima se la distanza corrente è maggiore
        distanza_massima = max(distanza_massima, distanza)

        # Calcola il tempo trascorso nel raggio di 100 metri dal punto di partenza
        if distanza <= 100:
            raggio += 1

    cordinate.append((x, y))  # Aggiungo le x e y a lista cordinate 
    dist.append(distanza)  # Aggiungo la distanza media corrente alla lista distanze
    pos.append((x, y))  # Aggiungi le x e y a lista pos

# Calcolo delle medie
distanza_media = sum(dist) / len(dist)        # la lista dist con distanze salvate, sum per sommare le distanze, len per numero elementi lista
posizione_media = (                           # caclolo posizione_media nello stesso modo (somma / elementi), ma dentro ps ci sono 2 varaibili disitine.
    sum(c[0] for c in pos) / len(pos),          # c[0] serve per assegnare a c ogni primo elemento (x) della coppia (x, y). Che verrano itinerato per la somma
    sum(c[1] for c in pos) / len(pos)           # c[1] serve per assegnare a c ogni primo elemento (y) della coppia (x, y). Che verrano itinerato per la somma
)                                               # non ce bisogno per len, perchè gli elemneti di pos (x, y), vengono cantati come 1 elemento e non 2
# Stampo le informazioni ottenute.
print("Dati di un esperimento: ")
print(f"        L'ubriaco si trova a coordinate:", cordinate)
print(f"        L'ubriaco è tornato al punto di partenza {count} volte.")
print(f"        Distanza massima dal punto centrale: {distanza_massima:.5f}")
print(f"        Percentuale di tempo trascorso nel raggio di 100 metri dal punto di partenza: {raggio}%")
print("Per esperimento ripetuto 1000 volte:")
print(f"        Distanza media media:", distanza_media)
print(f"        Posizione media finale:", posizione_media)

