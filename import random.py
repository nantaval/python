import random
joueurs = ["Lanto","Rija","Rado","Andry","Michael","Narovana","miravo","Tsiry","Dax","Koloina"]
random.shuffle(joueurs)

equipe1 = []
equipe2 = []

i = 0
while i < len(joueurs):
    if i < len(joueurs)//2:
        equipe1.append(joueurs[i])
    else:
        equipe2.append(joueurs[i])
    i += 1

print("ÉQUIPE 1 :", equipe1)
print("ÉQUIPE 2 :", equipe2)