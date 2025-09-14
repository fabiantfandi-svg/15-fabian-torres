n = 12345
suma = 0
while n > 0:
    suma += n % 10
    n //= 10
print("Suma:", suma)
