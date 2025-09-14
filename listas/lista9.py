def dividir_lista(lista, tamano):
    sub_listas = [lista[i:i+tamano] for i in range(0, len(lista), tamano)]
    return sub_listas


mi_lista = [1, 2, 3, 4, 5, 6, 7, 8]
tamano = 3
resultado = dividir_lista(mi_lista, tamano)
print("Lista dividida en partes iguales:", resultado)