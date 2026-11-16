# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana 10 números i crea dues llistes (parells i senars) sense utilitzar mètodes.
# Especificacions d'entrada: 10 nombres enters introduïts per l'usuari.

parells = []
senars = []

for i in range(10):
    num = int(input("Introdueix un número: "))
    if num % 2 == 0:
        parells += [num]
    else:
        senars += [num]

print("Parells:", parells)
print("Senars:", senars)
