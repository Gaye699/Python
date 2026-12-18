# Quiz Python
import random
from questions import questions
from pathlib import Path
from modele import Question

fichier_score = Path("score.txt")

#def creer_questions(donnees):
 #   resultat = []
  #  for d in donnees:
   #     resultat.append(Question(d["text"], d["reponse"]))
    #return resultat

def lire_scores():
    try:
        return fichier_score.read_text()
    except FileNotFoundError:
        return ""

def sauvegarder_score(nom, niveau, score):
    ligne = f"{nom}; {niveau}; {score}\n"
    contenu = lire_scores()
    fichier_score.write_text(contenu + ligne)

def est_correcte(reponse_utilisateur, bonne_reponse):
    return reponse_utilisateur.strip().lower() == bonne_reponse.lower()


def poser_question(question):
    reponse = input(question["text"] + " ")
    if est_correcte(reponse, question["reponse"]):
        print("Bonne réponse !")
        return True
    print("Raté, la réponse était", question["reponse"])
    return False


def afficher_resume(*lignes):
    print("-" * 20)
    for ligne in lignes:
        print(ligne)
    print("-" * 20)


def afficher_infos(**kwargs):
    for cle, valeur in kwargs.items():
        print(f"{cle} : {valeur}")


def choisir_niveau():
    print("Choisis ta difficulté :")
    print("1 - débutant")
    print("2 - intermédiaire")
    print("3 - expert")

    niveau = None
    while niveau is None:
        choix = input("Ton choix (1, 2 ou 3) : ")
        if choix == "1":
            niveau = "débutant"
        elif choix == "2":
            niveau = "intermédiaire"
        elif choix == "3":
            niveau = "expert"
        else:
            print("Choix invalide, recommence.")
    return niveau

def jouer():
    print("Bienvenue dans mon quiz !")
    nom = input("Quel est ton prénom ? ")
    print(f"Salut {nom}, c'est parti !")

    niveau = choisir_niveau()
    questions_du_niveau = questions[niveau]
    random.shuffle(questions_du_niveau)

    score = 0
    for question in questions_du_niveau:
        if poser_question(question):
            score += 1

    afficher_resume(
        f"Joueur : {nom}",
        f"Niveau : {niveau}",
        f"Score : {score}/{len(questions_du_niveau)}",
    )
    #afficher_infos(Joueur=nom, Score=score, Total=len(questions_du_niveau))

    sauvegarder_score(nom, niveau, score)

try:
    jouer()
except KeyboardInterrupt:
    print("\nQuiz interrompu.")
finally:
    print("Merci d'avoir joué !")
