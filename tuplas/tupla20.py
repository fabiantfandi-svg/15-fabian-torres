mi_tupla = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
pares = tuple(x for x in mi_tupla if x % 2 == 0)
print("Números pares:", pares)
