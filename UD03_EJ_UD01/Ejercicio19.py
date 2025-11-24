num1 = int(input("Introduce número 1: "))
num2 = int(input("Introduce número 2: "))
num3 = int(input("Introduce número 3: "))
if num1 > num2 :
    print("El numero", num1, "es mayor que ", num2)
else:
    if num1 == num2:
        if num2 > num3:
            if num1 == num3:
                print("El numero", num2, "es igual que ", num3, " mayor que ", num1)
            else:
                print("El numero", num2, "es igual que ", num3, " mayor que ", num1)
        else:
            print("El numero", num2, "es igual que ", num3, " mayor que ", num1)