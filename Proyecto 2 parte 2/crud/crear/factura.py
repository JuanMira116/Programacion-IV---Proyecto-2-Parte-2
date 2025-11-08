
from modelo.factura import Factura
from modelo.producto import Producto
from datetime import date

def crear_factura(fecha: date) -> Factura:
    return Factura(fecha)

def agregar_producto_a_factura(factura: Factura, producto: Producto):
    if not isinstance(producto, Producto):
        raise TypeError("Debe agregar un objeto de tipo Producto.")
    factura._productos.append(producto)