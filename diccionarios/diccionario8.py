palabra = "programacion"
conteo = {}
for letra in palabra:
    conteo[letra] = conteo.get(letra, 0) + 1
print("Frecuencia de letras:", conteo)
