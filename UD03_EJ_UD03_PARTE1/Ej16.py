num=-1
while(num<=0 or num>99999):
    num = int(input("Insertar un número: "))
num= str(num)

print("El número de dígitos que tiene el número ", num, " es: ", len(num))