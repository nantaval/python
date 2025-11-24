pas = int(input("par combien veux-tu compte? "))
limite =int(input("jusqu' a quelle limite veux - tu compter?"))
for i in range(pas,limite + 1,pas):
    print(i, end="-")