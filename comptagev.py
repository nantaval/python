# programme qui compte par un nombre jusqu'a la limite
#on demande a l' utilisateur par combien il veut compter
pas = int(input("par combien veux tu compter?(ex:2) "))

# on demande jusqu' a quelle limite il veut
limite = int(input("quelle est la limite?(ex:8) "))

#on commence a compter depuis le pas 
i = pas
#tant que i est plus petitou egal a la limite
while i <= limite:
    print(i, end="_")# affiche le nombre et reste sur la meme ligne
    i += pas #on ajoute le pas a chaque tour
print() #saute une ligne a la fin    