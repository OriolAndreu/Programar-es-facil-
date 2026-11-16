# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Llegeix una cadena de text de l'usuari i la mostra revertida sense utilitzar mètodes.
# Especificacions d'entrada: Una cadena de text introduïda per l'usuari.

text = input("Escriu una cadena: ")
invertida = ""

for lletra in text:
    invertida = lletra + invertida

print(invertida)
