
from decimal import Decimal
from datetime import date

class Factura:
    def __init__(self, fecha: date):
        if not isinstance(fecha, date):
            raise ValueError("La fecha es obligatoria y debe ser un objeto tipo date.")
        self._fecha = fecha
        self._productos = []

    @property
    def fecha(self):
        return self._fecha

    @property
    def productos(self):
        return list(self._productos)

    @property
    def valor_total(self):
        return sum((p.precio for p in self._productos), Decimal("0.00"))

    def __repr__(self):
        return f"Factura ({self._fecha}) - Total: ${self.valor_total:.2f}"