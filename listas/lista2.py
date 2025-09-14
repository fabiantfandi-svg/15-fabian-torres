def suma_elementos(lista):
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma


mi_lista = [10, 20, 30, 40, 50]
resultado = suma_elementos(mi_lista)
print("La suma de los elementos es:", resultado)