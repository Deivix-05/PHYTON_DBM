precio_articulo = int(input("Introduce el precio del articulo: "))
precio_venta = int(input("Introduce el precio de venta del articulo: "))
descuento =  ((precio_articulo - precio_venta) / precio_articulo ) * 100
print("El descuento es: " , descuento)