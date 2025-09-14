puntos = {"Ana": 80, "Luis": 95, "Marta": 90}
ordenado = dict(sorted(puntos.items(), key=lambda x: x[1], reverse=True))
print("Ordenado por puntaje:", ordenado)
