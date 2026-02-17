from math import * #import libreria math

# Dati sulla Cometa di Halley
G = 6.67e-11  # Costante gravitazionale della Cometa di Halley = 6.67 × 10 −11 𝑁 𝑚^2 / 𝑘𝑔^2 
massa_cometa = 2.2e14  # 2.2 × 101^4 𝑘𝑔
raggio_cometa = 4.7  # diametro = 9.4 𝑘𝑚. Diviso per 2 = raggio cometa = 4.7 km 

# Calcola la velocità di fuga dalla Cometa
velocita_fuga = sqrt(2 * G * massa_cometa / raggio_cometa)  


# Input della velocità di lancio in km/ora
while True:
    try:
        velocita_km = float(input("Inserisci la velocità di lancio dalla superficie della Cometa di Halley (in km/h): "))
        break
    except ValueError:
        print("Rinserire valore.")

# Converti la velocità in m/s
velocita_ms = velocita_km * 1000 / 3600

# Verifica se la velocità di lancio è sufficiente per la fuga
if velocita_ms <= velocita_fuga:
    print("La persona sarà in grado di tornare sulla superficie della Cometa di Halley.")
else:
    # Calcola la massa aggiuntiva necessaria per la fuga
    massa = (velocita_ms ** 2 * raggio_cometa) / G

    print("La persona non può tornare sulla superficie della Cometa di Halley.")
    print(f"La Cometa dovrebbe avere una massa aggiuntiva di {massa:.2e} kg per permettere il ritorno.") # Output in notazione scentifica format
