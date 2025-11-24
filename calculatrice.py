etat = True
while etat == True:
    print("entrer les infos demandes ou tapes '#' pour stopper")
    nb1 = input("entrer le premier nombre: ")
    if nb1 == "#":
        print("operation arrete par l'utilisateur")
        break    
    nb2 = input("entrer le deuxieme nombre: ")

    oper = input("tape : \n\t 1 pour addition \n\t 2 pour soustraction \n\t 3 pour multiplication \n\t 4 pour division\n\n")

    if oper == "1":
        print(float(nb1) + float(nb2))
    elif oper == "2":
        print(float(nb1) - float(nb2))
    elif oper == "3":
        print(float(nb1) * float(nb2))
    elif oper == "4":
        if nb2 == "0":
            print("Erreur: nombre non divisible par 0")
        else:
            print(float(nb1) / float(nb2))
    else:
        print("operateur non valide")