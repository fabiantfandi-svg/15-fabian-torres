import random
secreto = random.randint(1, 10)
intentos = 0
n = 0
while n != secreto:
    n = int(input("Adivina: "))
    intentos += 1
print("¡Acertaste en", intentos, "intentos!")
