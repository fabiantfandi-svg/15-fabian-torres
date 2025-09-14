def lista_vacia(lista):
    if not lista:
        return True
    else:
        return False


mi_lista = []
resultado = lista_vacia(mi_lista)
print("¿La lista está vacía?", resultado)