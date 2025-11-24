
animaux = ["tigre", "singe", "lion", "souris"]
i = 0
numero = 1
animaux = ["tigre", "singe", "lion", "souris"]
i = 0
while i < len(animaux):
     x = animaux[i]
     x_modifie = x[0].upper() + x[1:-1] + x[-1].upper()
     print(f"{i+1}. {x_modifie}")
     i += 1

     
