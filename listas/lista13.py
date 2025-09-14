def moda(lista):
    frecuencia = {}
    for elemento in lista:
        frecuencia[elemento] = frecuencia.get(elemento, 0) + 1
    return max(frecuencia, key=frecuencia.get)

mi_lista = [1, 2, 2, 3, 3, 3, 4]
print("Moda:", moda(mi_lista))


