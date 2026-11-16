# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Crea una llista amb noms i els ordena alfabèticament sense utilitzar mètodes.
# Especificacions d'entrada: No requereix entrada de l'usuari (llista definida al codi).

noms = ["Marc", "Anna", "Pau", "Clara", "Jordi"]
n = len(noms)

for i in range(n):
    for j in range(0, n - i - 1):
        if noms[j] > noms[j + 1]:
            aux = noms[j]
            noms[j] = noms[j + 1]
            noms[j + 1] = aux

print(noms)
