i = 1
negativo = 0
positivo = 0
while (i <= 100):
    n = int(input("Introduce un número no nulo: "))
    if n != 0:
        print("Llevas: ", i)
        if n < 0:
            print("Es número negativo")
            negativo =+ 1
            i =+ 1
        else:
            print("Es no número negativo")
            i =+ 1
            positivo =+ 1
    else:
        print("ERROR Tienes que introducir un número no nulo")

print("Hay", positivo, "números positivos")
print("Hay", positivo, "números positivos")