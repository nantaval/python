
animaux = "tigre"
i = 0
m = ""
while i < len(animaux):
    if len(animaux) - i == 1: #dernier tour du boucle
        
        m+=animaux[i].upper()
    else:
        m+=animaux[i]
    i +=1
print(m)

print(animaux[0] + animaux[1]+ animaux[2]+ animaux[3]+ animaux[4].upper())
