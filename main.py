from entidades.articulo import Articulo
from entidades.venta import Venta


articulo1 = Articulo("Manzana", 6, 30)
venta1 = Venta(0, "26/02/2026", "Juan Perez", 10)

total_venta1 = venta1.calcular_total(articulo1)
    
articulo2 = Articulo("Naranja", 4, 50)
venta2 = Venta(0, "27/02/2026", "Maria Lopez", 20)

total_venta2 = venta2.calcular_total(articulo2)

lista_de_articulos = [articulo1, articulo2]
lista_de_ventas = [venta1, venta2]

print("lista de articulos:")
for articulo in lista_de_articulos:
    print(f"Articulo: {articulo.nombre}, Precio: ${articulo.precio_unitario}")
print("\nlista de ventas:")
for venta in lista_de_ventas:
    print(f"Cliente: {venta.cliente}, Fecha: {venta.fecha}, Cantidad: {venta.cantidad}, Total: ${venta.total}")