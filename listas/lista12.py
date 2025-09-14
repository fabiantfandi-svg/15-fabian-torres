def filtrar_pares(lista):
    return [x for x in lista if x % 2 == 0]

mi_lista = [1, 2, 3, 4, 5, 6]
print("Números pares:", filtrar_pares(mi_lista))
