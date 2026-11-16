# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Llegeix una cadena de l'usuari i la mostra tota en majúscules sense utilitzar mètodes.
# Especificacions d'entrada: Una cadena de text introduïda per l'usuari.

minuscules = "abcdefghijklmnopqrstuvwxyzàèéíòóúüç"
majuscules = "ABCDEFGHIJKLMNOPQRSTUVWXYZÀÈÉÍÒÓÚÜÇ"

text = input("Introdueix un text: ")
resultat = ""

for lletra in text:
    if lletra in minuscules:
        for i in range(len(minuscules)):
            if minuscules[i] == lletra:
                resultat += majuscules[i]
    else:
        resultat += lletra

print(resultat)
