#Quiz
from questions import questions

print('Hello World')

nom = input("Quel est votre nom ? ")
print(f"Bienvenu sur mon quiz {nom}. C'est parti !")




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
