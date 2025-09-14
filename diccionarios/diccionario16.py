oracion = "python es genial y python es poderoso"
frecuencia = {}
for palabra in oracion.split():
    frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
print("Frecuencia de palabras:", frecuencia)
