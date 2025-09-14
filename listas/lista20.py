def es_palindromo(lista):
    return lista == lista[::-1]

mi_lista = [1, 2, 3, 2, 1]
print("¿Es palíndromo?", es_palindromo(mi_lista))
