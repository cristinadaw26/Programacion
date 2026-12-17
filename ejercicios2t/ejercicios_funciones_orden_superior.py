from typing import Iterator
# Ejercicio 1: Tenemos que obtener el precio con el iva incluido (el iva es del 21%)

precios = [10.00, 25.50, 14.99, 88.00]

def precios_iva_incluido(precios: list[float]) -> Iterator[float]:
    return map(lambda p: round(p * 1.21, 2), precios)


# Ejercicio 2: Tenemos que obtener el precio con el descuento incluido.

precios = [10.00, 25.50, 14.99, 88.00]
descuentos = [0.10, 0.25, 0.50, 0.30]
def precios_con_descuento(precios: list[float], descuento: list[float]) -> list[float]:
    res = []
    i = 0
    while i < len(precios):
        res.append(round(precios[i] * (1 - descuentos[i]),2))
        i += 1
        return res

# Ahora con map()

precios = [10.00, 25.50, 14.99, 88.00]
descuentos = [0.10, 0.25, 0.50, 0.30]
def precios_con_descuento(precios: list[float], descuentos: list[float]) -> list[float]:
    return list(map(lambda t: round(t[0] * (1 - t[1]),2) ,zip(precios, descuentos)))   

# ejercicio 3
# lista de notas de la cual cada elemento esta formada por una tupla.

from typing import Iterator
notas = [("Antonio", 7.5), ("María", 9.4), ("Andrés", 8.2), ("Pepe", 3.4)]

def calificaciones(notas: list[tuple[str, float]]) -> Iterator[float]:
    return map(lambda t: t[1], notas)

def aprobados(notas: list[tuple[str, float]]) -> Iterator[tuple[str, float]]:
    return filter(lambda t: t[1] >= 4.5, notas)
    


"""
Iterador: Actúa como un iterable de un solo uso, allí donde se espera un iterable, yo puedo poner un iterador
"""
