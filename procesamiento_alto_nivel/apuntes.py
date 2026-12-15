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

