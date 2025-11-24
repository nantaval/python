nombres = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
pairs = []
impairs = []
for n in nombres:
    if n % 2 == 0:       
        pairs.append(n)
    else:                
        impairs.append(n)
print("Nombres pairs :", pairs)
print("Nombres impairs :", impairs)