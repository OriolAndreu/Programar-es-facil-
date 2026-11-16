# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana 5 paraules a l'usuari i les emmagatzema en una llista sense utilitzar mètodes.
# Especificacions d'entrada: 5 paraules introduïdes per l'usuari.

paraules = []

for i in range(5):
    paraula = input("Introdueix una paraula: ")
    paraules += [paraula]

print(paraules)
