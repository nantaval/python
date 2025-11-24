import random
joueurs = ["Lanto", "Rija", "Rado", "Andry", "Michael", "Narovana", "Tambavy","Tsiry", "Dax", "Koloina", "Mickael", "Feno", "Tojo", "Mamy","Tiana", "Ravaka", "Sitraka", "Joel", "Noro", "Haja", "Sandy", "Tantely"]
random.shuffle(joueurs)
equipe1 = []
equipe2 = []
i = 0
while i < len(joueurs):
    if i < 11:
        equipe1.append(joueurs[i])
    else:
        equipe2.append(joueurs[i])
    i += 1

print("Équipe 1 :", equipe1)
print("Équipe 2 :", equipe2)