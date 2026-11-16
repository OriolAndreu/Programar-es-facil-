# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana una frase a l'usuari i compta quantes vocals conté sense utilitzar mètodes.
# Especificacions d'entrada: Una frase o cadena de text introduïda per l'usuari.

frase = input("Escriu una frase: ")
vocals= ["a","e","i","o","u","A","E","I","O","U"]
resultat = 0
for lletra in frase:
    if lletra in vocals:
        resultat = resultat + 1
print (f"Te {resultat} vocals")
