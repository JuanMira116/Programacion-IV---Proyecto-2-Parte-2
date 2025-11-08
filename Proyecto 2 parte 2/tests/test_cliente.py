
import pytest
from crud.crear.cliente import crear_cliente, agregar_factura_a_cliente
from modelo.factura import Factura

def test_creacion_cliente_valido():
    c = crear_cliente("Juan Perez", "123")
    assert c.nombre == "Juan Perez"
    assert c.cedula == "123"
    assert c.facturas == []

def test_agregar_factura_valida():
    c = crear_cliente("Ana", "321")
    f = Factura.__new__(Factura)  
    agregar_factura_a_cliente(c, f)
    assert len(c.facturas) == 1

def test_nombre_obligatorio():
    with pytest.raises(ValueError):
        crear_cliente("", "123")

def test_cedula_obligatoria():
    with pytest.raises(ValueError):
        crear_cliente("Juan", "")

def test_agregar_factura_invalida():
    c = crear_cliente("Carlos", "555")
    with pytest.raises(TypeError):
        agregar_factura_a_cliente(c, "no es factura")

def test_facturas_es_lista_copiada():
    c = crear_cliente("Laura", "111")
    facturas1 = c.facturas
    facturas1.append("falsa")
    assert len(c.facturas) == 0 