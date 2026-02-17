x = int(input("Inserirre un valore da testare: "))

print(x, " > 0 and ", x," < 100 ")
if x > 0 and x < 100:
    print("True")
else: 
    print("False")
print()
print("not (", x, " > 0 and ", x," < 100)")
if not (x > 0 and x < 100):
    print("True")
else: 
    print("False")
print()

print(x, " > 0 o ", x," < 100 ")
if x > 0 or x < 100:
    print("True")
else: 
    print("False")
print()
print("not (", x, " > 0 o ", x," < 100)")
if not (x > 0 or x < 100):
    print("True")
else: 
    print("False")
print()

print(x, " > 0 o 100 < ", x)
if x > 0 and 100 < x:
    print("True")
else: 
    print("False")
print()
print("not (", x, " > 0 o 100 < ", x,")")
if not (x > 0 or 100 < x):
    print("True")
else: 
    print("False")
print()

print(x, " > 0 and", x," < 100 o ", x, " uguale a -1")
if x > 0 and x < 100 or x == -1:
    print("True")
else: 
    print("False")
print()
print("not (", x, " > 0 and", x," < 100 o ", x, " uguale a -1)")
if not (x > 0 and x < 100 or x == -1):
    print("True")
else: 
    print("False")
print()