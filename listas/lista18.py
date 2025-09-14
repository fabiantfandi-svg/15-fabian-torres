def interseccion(lista1, lista2):
    return list(set(lista1) & set(lista2))

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
print("Intersección:", interseccion(a, b))
