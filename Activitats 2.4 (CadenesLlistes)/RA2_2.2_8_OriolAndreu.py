# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Defineix una funció que elimina tots els espais d'una cadena sense utilitzar mètodes.
# Especificacions d'entrada: Una cadena de text introduïda per l'usuari.

def eliminar_espais(cadena):
    sense_espais = ""
    for lletra in cadena:
        if lletra != " ":
            sense_espais += lletra
    return sense_espais

text = input("Introdueix una frase: ")
print(eliminar_espais(text))
