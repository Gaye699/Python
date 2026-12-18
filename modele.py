class Question:

    def __init__(self, texte, reponse, niveau="débutant"):
        self.texte = texte
        self.reponse = reponse
        self.niveau = niveau

    def verifier(self, reponse_utilisateur):
        return reponse_utilisateur.strip().lower() == self.reponse.lower()

    def afficher(self):
        return self.texte