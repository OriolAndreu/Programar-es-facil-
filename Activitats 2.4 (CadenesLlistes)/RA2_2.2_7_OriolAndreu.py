# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana una cadena i una lletra concreta, i compta quantes vegades apareix sense utilitzar mètodes.
# Especificacions d'entrada: Una cadena de text i una lletra introduïdes per l'usuari.

cadena = input("Introdueix una cadena: ")
lletra_buscar = input("Quina lletra vols comptar?: ")
comptador = 0

for lletra in cadena:
    if lletra == lletra_buscar:
        comptador += 1

print(f"La lletra apareix {comptador} vegades.")
