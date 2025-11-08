
from datetime import date
from decimal import Decimal
from crud.crear.cliente import crear_cliente, agregar_factura_a_cliente
from crud.crear.factura import crear_factura, agregar_producto_a_factura
from crud.crear.antibiotico import crear_antibiotico
from crud.crear.control_fertilizantes import crear_control_fertilizante
from crud.crear.control_plagas import crear_control_plaga

def main():
    try:
        cliente = crear_cliente("Juan Pérez", "12345")
        antibiotico = crear_antibiotico("Amoxicilina", 500, "Bovino", Decimal("15000"))
        control_fertilizante = crear_control_fertilizante("ICA123", "FertiMax", "Cada 30 días", date.today(), Decimal("40000"))
        control_plagas = crear_control_plaga("ICA999", "PlagaKill", "Cada 15 días", 7, Decimal("30000"))
        factura = crear_factura(date.today())

        agregar_producto_a_factura(factura, antibiotico)
        agregar_producto_a_factura(factura, control_fertilizante)
        agregar_producto_a_factura(factura, control_plagas)

        agregar_factura_a_cliente(cliente, factura)

        print("=" * 60)
        print("SISTEMA DE FACTURACIÓN AGRÍCOLA")
        print("=" * 60)

        print("\n=== Datos del Cliente ===")
        print(f"Nombre: {cliente.nombre}")
        print(f"Cédula: {cliente.cedula}")
        print(f"Número de facturas: {len(cliente.facturas)}")

        print("\n=== Factura ===")
        print(f"Fecha: {factura.fecha}")
        print("Productos comprados:")

        for p in factura.productos:
            print(f" - {p.nombre:<25} ${p.precio:,.2f}")

        print(f"\nTotal factura: ${factura.valor_total:,.2f}")

        print("\nEjecución finalizada correctamente.")
        print("=" * 60)

    except Exception as e:
        print("\nError durante la ejecución del debug:")
        print(f"Detalles: {e}")

if __name__ == "__main__":
    main()