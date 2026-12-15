#Quiz

print('Hello World')

nom = input("Quel est votre nom ? ")
print(f"Bienvenu sur mon quiz {nom}. C'est parti !")

score = 0
reponse = input("Question 1 : quel mot-clé sert à afficher du texte en Python : ")

if reponse.strip().lower() == "print":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était : print")

reponse = input("Question 2 : quel symbole est utilisé pour les commentaires en python : ")

if reponse.strip().lower() == "#":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était #")

reponse = input("Question 3 : quel fonction demande une saisi à l'utilisateur : ")

if reponse.strip().lower() == "input":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était input")

reponse = input("Question 4 : quel mot clé sert à une condition : ")

if reponse.strip().lower() == "if":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était input")

reponse = input("Question 6: quel module sert à crée un environnement virtuel : ")

if reponse.strip().lower() == "venv":
    print("Bonne réponse !")
    score += 1
else : 
    print("Raté la réponse était str")

reponse = input("Question 7: quel type est modifiable : list ou tuple : ")

if reponse.strip().lower() == "list":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était list")

reponse = input("Question 8: quel type associe des types à des valeurs : ")

if reponse.strip().lower() == "dict":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était dict")

reponse = input("Question 9: quel mot clé sert à faire une boucle sur une liste : ")

if reponse.strip().lower() == "for":
    print("Bonne réponse !")
    score += 1
else :
    print("Raté la réponse était for")


print(f"Votre score est de {score}")
