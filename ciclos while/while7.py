suma = 0
contador = 0
nota = float(input("Nota: "))
while nota != -1:
    suma += nota
    contador += 1
    nota = float(input("Nota: "))
print("Promedio:", suma/contador)
