
from modelo.control_fertilizantes import ControlDeFertilizantes

def crear_control_fertilizante(registro_ica, nombre, frecuencia_aplicacion, fecha_ultima_aplicacion, precio):
    return ControlDeFertilizantes(
        registro_ica = registro_ica,
        nombre = nombre,
        frecuencia_aplicacion = frecuencia_aplicacion,
        fecha_ultima_aplicacion = fecha_ultima_aplicacion,
        precio = precio
    )