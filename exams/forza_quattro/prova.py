G1 = []
G2 = []
for i in range(1, 8):
    for j in range(1, 7):
        if (i, j) in G1:
            print(' O ', end='')
        elif (i, j) in G2:
            print(' x ', end='')
        else:
            print(' - ', end='')
    print() 