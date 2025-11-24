#creer un programme qui convertis un nombre decimal en nombre binaire
#nombre binaire en decimal
while True:
    choix = input("tapez:\n 1 pour decimal vers binaire \n 2 binaire vers decimal :")
if choix == "1":
    nombre_decimal = int(input("entrez un nombre decimal: "))
    print("en binaire :", bin(nombre_decimal)[2:])
elif choix == "2":
    nombre_binaire = input("entrez un nombre binaire: ")
    print("en decimal :",int(nombre_binaire,2)) 
    
elif choix == "q":
    print("programme arrete par l' utilisateur.")
     
    
else:
    print("choix ivalide.")
