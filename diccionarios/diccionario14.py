dic = {"a": 1, "b": 2, "c": 1, "d": 3}
resultado = {}
for clave, valor in dic.items():
    if valor not in resultado.values():
        resultado[clave] = valor
print("Sin valores repetidos:", resultado)
