def mediana(lista):
    lista = sorted(lista)
    n = len(lista)
    medio = n // 2
    if n % 2 == 0:
        return (lista[medio - 1] + lista[medio]) / 2
    else:
        return lista[medio]

mi_lista = [7, 1, 3, 5, 9]
print("Mediana:", mediana(mi_lista))
