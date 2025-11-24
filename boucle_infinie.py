ndao = True
while ndao == True:
    ans = input("tape du texte ou tapes 'stop' pour arreter: ")
    if ans == "stop":
        print("programme arrete par l'utilisateur")
        ndao = False
    else:
        if ans.isnumeric() == True:
            print("valeur numerique")
        else:
            print("valeur non numerique")