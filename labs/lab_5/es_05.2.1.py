# numeri casuali 

a = 32310901
b = 1729
m = 2**24

r_old = int(input("Inserire valore r_old: "))

for i in range (1, 101):
    r_new = (a * r_old + b) % m
    print(i, "numero casuale: ", r_new)
    r_old = r_new

