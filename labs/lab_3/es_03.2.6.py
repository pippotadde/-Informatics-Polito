# Input del reddito e dello stato civile
reddito = float(input("Inserire il reddito imponibile: "))
stato_civile = input("Inserire lo stato civile (coniugato o non coniugato): ")

# Definizione delle soglie di reddito e delle aliquote fiscali
if stato_civile == "coniugato":
    soglie_reddito = [0, 16000, 64000]
    aliquote_fiscali = [0.10, 0.15, 0.25]
    deduzione_fiscale = [0, 1600, 8800]
else:
    soglie_reddito = [0, 8000, 32000]
    aliquote_fiscali = [0.10, 0.15, 0.25]
    deduzione_fiscale = [0, 800, 4400]

tasse = 0  # Inizializza l'importo delle tasse a 0

for i in range(len(soglie_reddito)):
    # Controlla se il reddito supera la soglia attuale
    if reddito > soglie_reddito[i]:
        # Calcola l'importo delle tasse per questa fascia di reddito
        tasse += (min(reddito, soglie_reddito[i + 1]) - soglie_reddito[i]) * aliquote_fiscali[i]

# Stampare l'importo delle tasse dovute
print(f"Tasse dovute: ${tasse:.2f}")
