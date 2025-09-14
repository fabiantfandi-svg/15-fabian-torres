clave = "python123"
intentos = 3
while intentos > 0:
    ingreso = input("Clave: ")
    if ingreso == clave:
        print("Acceso concedido")
        break
    intentos -= 1
if intentos == 0:
    print("Acceso bloqueado")
