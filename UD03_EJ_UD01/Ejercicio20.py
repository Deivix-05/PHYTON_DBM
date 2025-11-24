N = int(input("Introduce un número: "))
factorial = 1
i = 1
if N >= 0:
    while (N > i):
        factorial = factorial * i
        i = i + 1
    print("El factorial es: ", factorial)
else:
    print("El número debe ser mayor a 0")