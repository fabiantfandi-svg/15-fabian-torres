estudiantes = {
    "Ana": [4.0, 3.5, 4.2],
    "Luis": [3.8, 4.5, 4.0]
}
promedios = {nombre: sum(notas)/len(notas) for nombre, notas in estudiantes.items()}
print("Promedios:", promedios)
