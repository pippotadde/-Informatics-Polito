# Ottieni input per l'auto ibrida
print("Inserisci i dati dell'auto ibrida:")
costo_ibrida = float(input("Inserisci il costo di un'auto nuova: "))
carburante_ibrida = float(input("Inserisci il costo del carburante/elettricità: "))
efficienza_ibrida = float(input("Inserisci l'efficienza in chilometri al litro (o al kWh) dell'auto ibrida: "))
rivendita_ibrida = float(input("Inserisci la stima del valore di rivendita dell'auto usata dopo 5 anni: "))

# Ottieni input per l'auto a benzina
print("Inserisci i dati dell'auto a benzina:")
costo_benzina = float(input("Inserisci il costo di un'auto nuova: "))
carburante_benzina = float(input("Inserisci il costo del carburante: "))
efficienza_benzina = float(input("Inserisci l'efficienza in chilometri al litro dell'auto a benzina: "))
rivendita_benzina = float(input("Inserisci la stima del valore di rivendita dell'auto usata dopo 5 anni: "))

km_anno = 30000  # Stima dei chilometri percorsi in un anno

# Calcola il costo totale di proprietà per l'auto ibrida
consumo_ibrida = km_anno / efficienza_ibrida
costo_annuo_ibrida = consumo_ibrida * carburante_ibrida
costo_totale_ibrida = costo_ibrida + costo_annuo_ibrida * 5 - rivendita_ibrida

# Calcola il costo totale di proprietà per l'auto a benzina
consumo_annuo_benzina = km_anno / efficienza_benzina
costo_annuo_benzina = consumo_annuo_benzina
costo_totale_benzina = costo_benzina + costo_annuo_benzina * 5 - rivendita_benzina

# Confronta i costi totali e stampa risultato
if costo_totale_ibrida < costo_totale_benzina:
    print("È conveniente comprare un'auto ibrida.")
else:
    print("È conveniente comprare un'auto a benzina.")

print("Costo totale di proprietà dell'auto ibrida: ${:.2f}".format(costo_totale_ibrida))
print("Costo totale di proprietà dell'auto a benzina: ${:.2f}".format(costo_totale_benzina))
