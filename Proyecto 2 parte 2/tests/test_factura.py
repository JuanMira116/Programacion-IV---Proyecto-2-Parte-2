
import pytest
from decimal import Decimal
from datetime import date
from crud.crear.factura import crear_factura, agregar_producto_a_factura
from modelo.producto import Producto

def test_creacion_factura_valida():
    f = crear_factura(date.today())
    assert f.valor_total == Decimal("0.00")
    assert f.productos == []

def test_agregar_producto_valido():
    f = crear_factura(date.today())
    p = Producto("Vacuna", Decimal("10.00"))
    agregar_producto_a_factura(f, p)
    assert len(f.productos) == 1
    assert f.valor_total == Decimal("10.00")

def test_fecha_invalida():
    with pytest.raises(ValueError):
        crear_factura("2025-01-01")

def test_agregar_producto_invalido():
    f = crear_factura(date.today())
    with pytest.raises(TypeError):
        agregar_producto_a_factura(f, "no_producto")