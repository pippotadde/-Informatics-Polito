import math

# Funzione per calcolare il diametro del cavo in base al numero di calibro (wire gauge)
def diameter(wire_gauge):
    wire_diameter = 0.127 * pow(92, (36 - wire_gauge) / 39)
    print("Diametro: ", wire_diameter)

# Funzione per calcolare la resistenza del cavo di rame in base alla lunghezza e al calibro del cavo
def copper_wire_resistance(length, wire_gauge):
    Cu_wire_resistance = (4 * (1.678 * pow(10, -8)) * length) / (math.pi * pow(wire_gauge, 2))
    print("Resistenza cavo di rame:", Cu_wire_resistance)

# Funzione per calcolare la resistenza del cavo d'alluminio in base alla lunghezza e al calibro del cavo
def aluminum_wire_resistance(length, wire_gauge):
    Al_wire_resistance = (4 * (2.82 * pow(10, -8)) * length) / (math.pi * pow(wire_gauge, 2))
    print("Resistenza cavo d'alluminio:", Al_wire_resistance)

# Input del calibro del cavo (wire gauge)
while True:
    try:
        wire_gauge = float(input("Inserire AWG: "))
        if wire_gauge >= 0:
            break
    except ValueError:
        print("Inserire un valore valido. ")

# Calcolo e stampa del diametro del cavo
diameter(wire_gauge)

# Input della lunghezza del cavo
while True:
    try:
        length = int(input("Inserire lunghezza cavo: "))
        if length >= 0:
            break
    except ValueError:
        print("Inserire un valore valido. ")

# Calcolo e stampa della resistenza del cavo di rame
copper_wire_resistance(length, wire_gauge)

# Calcolo e stampa della resistenza del cavo d'alluminio
aluminum_wire_resistance(length, wire_gauge)
