# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana una paraula i guarda cada lletra en una llista sense utilitzar mètodes.
# Especificacions d'entrada: Una paraula introduïda per l'usuari.

paraula = input("Introdueix una paraula: ")
lletres = []

for lletra in paraula:
    lletres += [lletra]

print(lletres)
