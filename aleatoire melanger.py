

noms = ["Rigo", "Mamy", "Valisoa", "Safidy", "Sanda"]
melange = []
i = 0

print("Appuie plusieurs fois sur Entrée pour mélanger !")

# Tant qu’il reste des noms
while len(noms) > 0:
    # On demande à l'utilisateur d'appuyer sur Entrée
    input("→ Appuie sur Entrée pour continuer : ")
    
    # On utilise la longueur de la liste pour calculer une position différente à chaque fois
    pos = (i * len(noms) + i + 1) % len(noms)
    
    # On prend ce nom et on le met dans la nouvelle liste
    melange.append(noms[pos])
    

    # On enlève ce nom de la liste d’origine
    noms.pop(pos)
    
    # On augmente i
    i = i + 1

# Affichage du résultat final
print("\nVoici la liste mélangée :")
i = 0
while i < len(melange):
    print(melange[i])
    i = i + 1