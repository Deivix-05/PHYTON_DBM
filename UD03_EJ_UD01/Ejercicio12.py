num = 0
num_pares = 0
while num<=200:
    if num % 2 == 0:
        print("El número " , num , " es par")
        num = num + 1
        num_pares = num_pares + 1
    else:
        print("El número " , num , " no es par")
        num = num + 1
print("Hay un total de: " , num_pares , "números pares")
