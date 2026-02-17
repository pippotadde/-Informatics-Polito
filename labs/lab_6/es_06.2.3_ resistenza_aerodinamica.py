# Definizione della funzione per calcolare la forza di resistenza e la potenza necessaria
def forza_resistenza(v):
    p = 1.23    # kg/m^3 densità dell'aria
    A = 2.5     # m^2 l’area proiettata dell’auto
    C = 0.2     # coefficiente di resistenza aerodinamica
    fd = 0.5 * p * (v ** 2) * A * C
    potenza = fd * v
    hp = potenza / 745.7
    print(f"La potenza necessaria per superare la forza di resistenza ({fd})-")
    print(f"Equivalente a: {round(potenza, 5)} Watt o {round(hp, 5)} Cavalli.")

# Input da parte dell'utente
while True:
    try:
        v = float(input("Inserire la velocità dell'auto: "))  # m/s velocità
        if v >= 0:
            break
    except ValueError:
        print("Inserire un valore valido. ")

# Chiamata della funzione con la velocità fornita
forza_resistenza(v)
