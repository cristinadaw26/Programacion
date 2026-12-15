it = iter(iterable)
while True:
    try:
        elem = next(elem)
        print(elem)
    except StopIteration:
        break


# Otra forma de hacerlo es con un azúcar sintáctico del ejemplo de arriba (bucle for)

for elem in iterable:
    print(elem)

# índice: 0    1    2
lista = ['a', 'b', 'c']

for i,e in enumerate(lista):
	print(i, e)

""" La función enumerate devuelve un iterador y se escribe de la siguiente 
forma:
	enumerate(iterable) (y devuelve un iterador)

EXAMEN: Diferencias entre iterador e iterable


"""

