datos = {"a": 5, "b": 15, "c": 8, "d": 20}
filtrado = {k: v for k, v in datos.items() if v > 10}
print("Filtrado:", filtrado)
