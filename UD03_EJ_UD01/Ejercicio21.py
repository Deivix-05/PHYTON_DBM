i = 1
negativo = 0
while (i <= 100):
    n = int(input("Introduce un número no nulo: "))
    if n != 0:
        print("Llevas: ", i)
        if n < 0:
            print("Es número negativo")
            negativo = negativo + 1
            i = i + 1
        else:
            print("Es no número negativo")
            i = i + 1
    else:
        print("ERROR Tienes que introducir un número no nulo")
if negativo > 0:
    print("Si hay número negativo")
else:
    print("No hay número negativo")