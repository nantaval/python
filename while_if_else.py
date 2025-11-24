animaux = ["tigre"]
i=0
y=1
while i<len(animaux):
    x=animaux
    if i<1:
        print(f"{y} = {x[i].upper()}")
    else:     
        print(f"{y} = {x[i]}")
        y+=1
        i+=1