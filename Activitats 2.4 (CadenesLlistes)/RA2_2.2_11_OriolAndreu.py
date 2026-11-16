# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Crea una llista amb 5 nombres i imprimeix el major i el menor sense utilitzar mètodes.
# Especificacions d'entrada: No requereix entrada de l'usuari (llista definida al codi).

nombres = [12, -5, 8, 21, 3]
pos = 0
major = nombres[pos]
menor = nombres[pos]

for num in nombres:
    if num > major:
        major = num
    if num < menor:
        menor = num

print("Major:", major)
print("Menor:", menor)
