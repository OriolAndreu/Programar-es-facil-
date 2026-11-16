# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana una paraula i verifica si és un palíndrom sense utilitzar mètodes.
# Especificacions d'entrada: Una paraula introduïda per l'usuari.

paraula = input("Digues una paraula: ")
invertida = ""

for lletra in paraula:
    invertida = lletra + invertida

if paraula == invertida:
    print("És un palíndrom.")
else:
    print("No és un palíndrom.")
