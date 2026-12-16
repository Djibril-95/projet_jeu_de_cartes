import random


class carte:
    COULEURS = ("cœur", "carreau", "trèfle", "pique")
    VALEURS = {
        1: "As",
        11: "Valet",
        12: "Dame",
        13: "Roi",
    }

    def __init__(self, couleur, valeurs):
        self.couleur = couleur
        self.valeurs = valeurs

    def __str__(self):
        nom = self.VALEURS.get(self.valeurs, str(self.valeurs))
        return f"{nom} de {self.couleur}"


class Paquet:
    def __init__(self):
        self.cartes = [
            carte(couleur, valeur)
            for couleur in carte.COULEURS
            for valeur in range(1, 14)
        ]

    def melanger(self):
        random.shuffle(self.cartes)

    def distribuer(self):
        milieu = len(self.cartes) // 2
        return self.cartes[:milieu], self.cartes[milieu:]


class joueur:
    def __init__(self, nom,cartes):
        self.nom = nom
        self.cartes= cartes
        
    def tirer_carte(self):
        return self.cartes.pop(0)
    

        