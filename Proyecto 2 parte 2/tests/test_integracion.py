
import pytest
from decimal import Decimal
from datetime import date
from crud.crear.cliente import crear_cliente, agregar_factura_a_cliente
from crud.crear.factura import crear_factura, agregar_producto_a_factura
from crud.crear.antibiotico import crear_antibiotico
from crud.crear.control_fertilizantes import crear_control_fertilizante
from crud.crear.control_plagas import crear_control_plaga
from modelo.producto import Producto


def test_cliente_con_factura_simple():
    c = crear_cliente("Mario", "999")
    f = crear_factura(date.today())
    agregar_factura_a_cliente(c, f)
    assert len(c.facturas) == 1


def test_factura_con_multiples_productos_y_total():
    f = crear_factura(date.today())
    p1 = Producto("Desparasitante", Decimal("15.00"))
    p2 = Producto("Vitaminas", Decimal("5.00"))
    agregar_producto_a_factura(f, p1)
    agregar_producto_a_factura(f, p2)
    assert f.valor_total == Decimal("20.00")


def test_factura_con_antibiotico():
    f = crear_factura(date.today())
    a = crear_antibiotico("Penicilina", 500, "Caprino", Decimal("30.00"))
    agregar_producto_a_factura(f, a)
    assert f.valor_total == Decimal("30.00")


def test_cliente_con_multiples_facturas_y_totales():
    c = crear_cliente("Laura", "888")
    f1 = crear_factura(date.today())
    f2 = crear_factura(date.today())
    p = Producto("Vacuna Triple", Decimal("20.00"))
    agregar_producto_a_factura(f1, p)
    agregar_producto_a_factura(f1, p)
    agregar_producto_a_factura(f2, p)
    agregar_factura_a_cliente(c, f1)
    agregar_factura_a_cliente(c, f2)
    total_cliente = sum(f.valor_total for f in c.facturas)
    assert total_cliente == Decimal("60.00")


def test_factura_con_producto_control_plagas():
    f = crear_factura(date.today())
    p = crear_control_plaga("ICA001", "PlagaStop", "15 días", 15, 10)
    agregar_producto_a_factura(f, p)
    agregar_producto_a_factura(f, p)
    assert f.valor_total == Decimal("20.00") 


def test_factura_con_producto_control_fertilizantes():
    f = crear_factura(date.today())
    p = crear_control_fertilizante("ICA002", "FertiGrow", "7 días", date.today(), Decimal("40.00"))
    agregar_producto_a_factura(f, p)
    assert f.valor_total == Decimal("40.00")


def test_cliente_agrega_factura_invalida():
    c = crear_cliente("Mario", "999")
    with pytest.raises(TypeError):
        agregar_factura_a_cliente(c, "no_factura")


def test_factura_agregar_producto_invalido():
    f = crear_factura(date.today())
    with pytest.raises(TypeError):
        agregar_producto_a_factura(f, "cadena")