
from modelo.cliente import Cliente
from modelo.factura import Factura

def crear_cliente(nombre: str, cedula: str) -> Cliente:
    return Cliente(nombre, cedula)

def agregar_factura_a_cliente(cliente: Cliente, factura: Factura):
    if not isinstance(factura, Factura):
        raise TypeError("Debe agregar un objeto de tipo Factura.")
    
    cliente._facturas.append(factura)