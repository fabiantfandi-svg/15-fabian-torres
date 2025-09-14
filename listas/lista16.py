def dos_mayores(lista):
    return sorted(lista, reverse=True)[:2]

mi_lista = [12, 45, 7, 99, 34, 23]
print("Dos mayores:", dos_mayores(mi_lista))
