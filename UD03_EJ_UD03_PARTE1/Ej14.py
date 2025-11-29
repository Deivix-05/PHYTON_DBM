num1=input("Introducir un primer número: ")
num2=input("Introducir un segundo número: ")
if(num1!=num2):
    if(num1>num2):
        print("El número ", num1, "es el mayor de los dos.")
    else:
        print("El número ", num2," es el mayor de los dos.")
else:
    print("Los dos número son iguales ", num1)