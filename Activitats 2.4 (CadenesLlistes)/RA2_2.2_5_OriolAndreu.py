# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Substitueix totes les lletres "a" (i "A") per "@" en una frase donada sense utilitzar mètodes.
# Especificacions d'entrada: Una frase o cadena de text introduïda per l'usuari.

frase = input("Digues una frase: ")
nova_frase = ""

for lletra in frase:
    if lletra == "a":
        nova_frase += "@"
    else:
        nova_frase += lletra
print(nova_frase)