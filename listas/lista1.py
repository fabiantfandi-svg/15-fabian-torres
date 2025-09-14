def encontrar_maximo(lista):
    maximo = lista[0]
    for elemento in lista:
        if elemento > maximo:
            maximo = elemento
    return maximo


mi_lista = [12, 45, 78, 34, 99, 23]
resultado = encontrar_maximo(mi_lista)
print("El elemento máximo es:", resultado)