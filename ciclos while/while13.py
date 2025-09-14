saldo = 1000
while saldo > 0:
    retiro = int(input("Cantidad a retirar: "))
    if retiro <= saldo:
        saldo -= retiro
    else:
        print("Saldo insuficiente")
    print("Saldo actual:", saldo)
