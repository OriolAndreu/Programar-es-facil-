# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Multiplica per 2 tots els elements d'una llista de números sense utilitzar mètodes.
# Especificacions d'entrada: No requereix entrada de l'usuari (llista definida al codi).

nombres = [2, 4, 6, 8, 10]
multiplicats = []

for num in nombres:
    multiplicats += [num * 2]

print(multiplicats)
