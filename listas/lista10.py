def encontrar_posicion(lista, elemento):
    if elemento in lista:
        posicion = lista.index(elemento)
        return posicion
    else:
        return -1


mi_lista = [10, 20, 30, 40, 50]
elemento = 30
resultado = encontrar_posicion(mi_lista, elemento)
if resultado != -1:
    print(f"{elemento} se encuentra en la posición {resultado}.")
else:
    print(f"{elemento} no se encuentra en la lista.")