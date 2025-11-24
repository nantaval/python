import random As rand
joueurs = ["Lanto","Rija","Rado","Andry","Michael","Narovana","miravo","Tsiry","Dax","Koloina"]
#random.shuffle(joueurs)

equipe1 = []
equipe2 = []

i = 0
while i < len(joueurs):
    #if i < len(joueurs)//2:
    rand = random.random(len(joueurs)-1)
    equipe1.append(joueurs[rand])
    #else:
    equipe2.append(joueurs[rand])
    i += 1

print("ÉQUIPE 1 :", equipe1)
print("ÉQUIPE 2 :", equipe2)