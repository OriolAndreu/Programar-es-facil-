# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Defineix una funció que suma tots els nombres d'una llista sense utilitzar mètodes.
# Especificacions d'entrada: Una llista de nombres passada com a paràmetre.

def sumar_llista(llista):
    suma = 0
    for num in llista:
        suma += num
    return suma

nombres = [4, -2, 7, 1, 9]
print("La suma és:", sumar_llista(nombres))
