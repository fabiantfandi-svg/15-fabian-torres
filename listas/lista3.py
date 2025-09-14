def contar_elemento(lista, elemento):
    contador = 0
    for item in lista:
        if item == elemento:
            contador += 1
    return contador


mi_lista = [2, 4, 6, 4, 8, 4, 10]
elemento = 4
resultado = contar_elemento(mi_lista, elemento)
print(f"{elemento} aparece {resultado} veces en la lista.")