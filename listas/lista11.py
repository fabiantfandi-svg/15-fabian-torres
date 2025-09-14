def promedio_lista(lista):
    return sum(lista) / len(lista) if lista else 0

mi_lista = [10, 20, 30, 40, 50]
print("Promedio:", promedio_lista(mi_lista))
