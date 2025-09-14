def eliminar_elemento(lista, valor):
    return [x for x in lista if x != valor]

mi_lista = [1, 2, 3, 2, 4, 2, 5]
print("Lista sin el 2:", eliminar_elemento(mi_lista, 2))
