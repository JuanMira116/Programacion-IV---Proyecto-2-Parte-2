
from modelo.control_plagas import ControlDePlagas

def crear_control_plaga(registro_ica, nombre, frecuencia_aplicacion, periodo_carencia, precio):
    return ControlDePlagas(
        registro_ica = registro_ica,
        nombre = nombre,
        frecuencia_aplicacion = frecuencia_aplicacion,
        periodo_carencia = periodo_carencia,
        precio = precio
    )