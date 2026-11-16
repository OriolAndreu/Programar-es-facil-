# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Defineix una funció que retorna una llista al revés sense utilitzar mètodes.
# Especificacions d'entrada: Una llista passada com a paràmetre.

def invertir_llista(llista):
    invertida = []
    for element in llista:
        invertida = [element] + invertida
    return invertida

nombres = [10, 20, 30, 40, 50]
print(invertir_llista(nombres))
