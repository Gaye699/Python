#Quiz

print('Hello World')

nom = input("Quel est votre nom ? ")
print(f"Bienvenu sur mon quiz {nom}. C'est parti !")


questions = [
    {"text": "quel mot-clé sert à afficher du texte en Python : ", "reponse": "print"},
    {"text": "quel symbole est utilisé pour les commentaires en python :", "reponse": "#"},
    {"text": "quel fonction demande une saisi à l'utilisateur : ", "reponse": "input"},
    {"text": "quel mot clé sert à une condition : ", "reponse": "if"},
    {"text": "quel module sert à crée un environnement virtuel : ", "reponse": "venv"},
    {"text": "quel type est modifiable : list ou tuple : ", "reponse": "list"},
    {"text": "quel type associe des types à des valeurs : ", "reponse": "dict"},
    {"text": "quel mot clé sert à faire une boucle sur une liste : ", "reponse": "for"},
    {"text": "Quel bloc permet d'intercepter et de gérer une erreur (exception) : ", "reponse": "try"},
    {"text": "Quel module de la bibliothèque standard sert à manipuler les dates et l'heure : ", "reponse": "datetime"}

]

def est_correcte(reponse_utilisateur, bonne_reponse):
    return reponse_utilisateur.strip().lower() == bonne_reponse.lower()

def poser_question(question):
    reponse = input(question["text"] + " ")
    if est_correcte(reponse, question["reponse"]):
        print("Bonne réponse !")
        return True
    print("Raté, la réponse était", question["reponse"])
    return False

score = 0
for question in questions:
    if poser_question(question):
        score += 1

def afficher_resume(*lignes):
    print("-" * 20)
    for ligne in lignes:
        print(ligne)
    print("-" * 20)

afficher_resume(f"Joueur : {nom}", f"Score : {score}/{len(questions)}")

def afficher_infos(**kwargs):
    for cle, valeur in kwargs.items():
        print(f"{cle} : {valeur}")

afficher_infos(Joueur=nom, Score=score, Total=len(questions))
