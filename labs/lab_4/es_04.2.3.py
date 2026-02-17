# input velocita iniziale
while True:
    try:
        v0 = float(input("inserire velocità inziale della palla (m/s): ")) 
        if v0 > 0:
            break
    except ValueError:
        print("Inserire un valore valido.")

# Variabili
G = float(9.81)             # Gravità
DELTA_T = float(0.01)       # Incremneto secondi
t1 =  0                     # Tempo
t2 =  0                     # Tempo per confronto
p1 = 0                      # Posizione simulata palla
p2 = 0                      # Posizione esatta palla
v = v0                      # Velocità palla

# Finchè posizione è sompra lo 0
while p1 >= 0:
    t2 = t1                                     # Assegna a t2 il valore t1, prima di incremtare t1
    t1 = t1 + DELTA_T                           # incremeta il tempo di denta t
    p1 = p1 + (v * DELTA_T)                     # Calcola posizione simulazione con la forumla
    v = v - (G * DELTA_T)                       # Calcola posizione simulazione con la forumla
    p2 = (v0 * t1) - (0.5 * G * (t1 ** 2))      # Calcolo posizione esatta
    
    # Una sola stampa al secondo
    if int(t1) != int(t2):                      # Se l'intero di t1 è diverso dal intero di t2 stampa
        print(f"Tempo: {int(t1)}s - posizione simulata: {p1} - posizione esatta: {p2}") 



