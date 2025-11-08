
from modelo.antibiotico import Antibiotico

def crear_antibiotico(nombre, dosis, tipo_animal, precio):
    return Antibiotico(
        nombre = nombre,
        dosis = dosis,
        tipo_animal = tipo_animal,
        precio = precio
    )