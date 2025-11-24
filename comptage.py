while True:
    choix = input("Tapez :\n 1 pour compter par un nombre\n q pour quitter : ")

    if choix == "1":
        pas = int(input("Par combien voulez-vous compter ? (ex : 2) : "))
        limite = int(input("Jusqu'à quelle limite ? (ex : 8) : "))

        # Vérification du pas
        if pas == 0:
            print("Le pas ne peut pas être 0.\n")
            continue

        print("Résultat : ", end="")

        # Compter en utilisant une boucle while
        i = pas
        while i <= limite:
            print(i, end=" - ")
            i += pas

        print("\n")  # Saut de ligne après l'affichage

    elif choix == "q":
        print("Programme arrêté par l'utilisateur.")
        break

    else:
        print("Choix invalide.\n")