import math
longitud_radio = int(input("Introduce el radio "))
diametro = longitud_radio * 2
longitud_circunferencia = math.pi * diametro
area_circulo = math.pi * longitud_radio ** 2
volumen_esfera = 4/3 * math.pi * longitud_radio ** 3
print("El diametro del circulo es: " , diametro , ", la longitud de la circunferencia es: " , longitud_circunferencia , ", el area del circulo: " , area_circulo , " y el volumen de la esfera es: " , volumen_esfera)