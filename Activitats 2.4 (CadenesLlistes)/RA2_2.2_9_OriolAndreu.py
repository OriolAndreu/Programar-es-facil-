# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Divideix una frase en paraules i les mostra una per una sense utilitzar mètodes.
# Especificacions d'entrada: Una frase introduïda per l'usuari.

frase = input("Introdueix una frase: ")
paraula = ""

for lletra in frase:
    if lletra != " ":
        paraula += lletra
    else:
        if paraula != "":
            print(paraula)
            paraula = ""

if paraula != "":
    print(paraula)
