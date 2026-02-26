from entidades.articulo import Articulo

class Venta:
    
    def __init__(self, total: int, fecha: str, cliente: str, cantidad: int):
        self.total = total
        self.fecha = fecha
        self.cliente = cliente
        self.cantidad = cantidad

    def calcular_total(self, articulo):
        self.total = self.cantidad * articulo.precio_unitario