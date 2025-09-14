def rotar_izquierda(lista):
    if not lista:
        return lista
    return lista[1:] + [lista[0]]

mi_lista = [1, 2, 3, 4, 5]
print("Lista rotada a la izquierda:", rotar_izquierda(mi_lista))
