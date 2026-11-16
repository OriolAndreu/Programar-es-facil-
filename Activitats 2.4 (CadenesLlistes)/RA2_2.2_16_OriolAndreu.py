# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Elimina els elements duplicats d'una llista sense utilitzar mètodes.
# Especificacions d'entrada: No requereix entrada de l'usuari (llista definida al codi).

llista = [1, 2, 2, 3, 4, 1, 5, 3]
sense_duplicats = []

for element in llista:
    if element not in sense_duplicats:
        sense_duplicats += [element]

print(sense_duplicats)
