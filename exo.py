animaux = ["souris","singe","tigre"]
i = 0
while i < len (animaux) :
    X = animaux[i]
    x_modifie = (X[0] + X[1 :-1] . upper() + X[-1])
    print(f"{i + 1} . {x_modifie}") 
    i += 1
