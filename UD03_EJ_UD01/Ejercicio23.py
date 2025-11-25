num = 1
negativo = 0
positivo = 0
while (num != 0):
    num = int(input("Introduce un número no nulo, para cerrar el programa introduzca un 0: "))

    if num < 0:
        print("Es número negativo")
        negativo =+ 1
    if num > 0:
        print("Es no número negativo")
        positivo =+ 1
print("Hay", positivo, "números positivos")
print("Hay", positivo, "números positivos")