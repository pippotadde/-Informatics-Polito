import random   # imposto libraria comandi random

cordinate = []  # Inizializzo la lista delle coordinate
x = 0           # Coordinata nord e sud
y = 0           # Coordinata est e ovest

for i in range(1, 101):  # Ciclo che ripete il blocco di istruzioni 100 volte (incroci)
    z = random.randint(0, 1)  # z selezionato a caso fra 0 e 1
    if z == 0:  # Se z è 0, l'ubriaco può andare a est o ovest
        y1 = random.choice([-1, 1])  # y selezionato a caso tra -1 e 1 (est o ovest)
        y = y + y1  # Aggiungo la scelta alle coordinate attuali
    if z == 1:  # Se z è 1, l'ubriaco può andare a sud o nord
        x1 = random.choice([-1, 1])  # x selezionato a caso tra -1 e 1 (sud o nord)
        x = x + x1  # Aggiungo la scelta alle coordinate attuali

    cordinate.append((x, y))  # Aggiungo le coordinate attuali alla lista cordinate

print("L'ubriaco si trova a coordinate:", cordinate)
