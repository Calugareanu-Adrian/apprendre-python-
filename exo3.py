#L'ordinateur choisit un nombre aléatoire entre 1 et 100.

#Le joueur entre un nombre.

#Si le nombre est trop petit, Python affiche «C'est plus ».

#Si le nombre est trop grand, Python affiche « C'est moins ».

#Quand le joueur trouve le bon nombre, le programme affiche « Bravo, tu as gagné ! ».

import random

nombre_secret = random.randint(1, 100)

reponse = 0
tentatives = 0

while tentatives < 10:

    reponse = int(input("Devine le nombre : "))

    tentatives = tentatives + 1

    if reponse < nombre_secret:
        print("C'est plus")
        print("tentatives", tentatives)

    elif reponse > nombre_secret:
        print("C'est moins")
        print("tentatives", tentatives)

    elif reponse == nombre_secret:
        print("Bravo, tu as gagné !")
        print("Tu as trouvé en", tentatives, "tentatives")
        break

if reponse != nombre_secret:
    print("Perdu ! Le nombre était", nombre_secret)
     
