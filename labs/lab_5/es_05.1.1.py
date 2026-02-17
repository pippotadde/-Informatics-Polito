c = False

for i in range (0, 3):
    pin = str(input("Inserire il pin: "))
    if pin == "1234":
        print("Your pin is correct")
        c = True
        break
    else:
        print("Your pin is inccorect")

if c == True:
    print("Good day.")
else: 
    print("Your bank card is blocked")