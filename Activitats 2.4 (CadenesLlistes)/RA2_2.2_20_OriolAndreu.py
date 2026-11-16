# Curs: 2026-2027
# Estudis: ASIX (Administració de Sistemes Informàtics en Xarxa)
# Autor: Oriol Andreu
# Data: 15/11/2026
# Descripció: Demana una llista de paraules i crea una nova llista només amb les que comencen per vocal.
# Especificacions d'entrada: 5 paraules introduïdes per l'usuari.

vocals = "aeiouAEIOUàèéíòóúÀÈÉÍÒÓÚ"
paraules = []
comencen_vocal = []
pos = 0

for i in range(5):
    paraula = input("Introdueix una paraula: ")
    paraules += [paraula]

for paraula in paraules:
    if paraula[pos] in vocals:
        comencen_vocal += [paraula]

print(comencen_vocal)
