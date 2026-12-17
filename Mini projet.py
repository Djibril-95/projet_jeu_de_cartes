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
    
    def ajouter_cartes(self, cartes_gagnees):
        for carte in cartes_gagnees:
            self.cartes.append(carte)
        
class jeu:
    def __init__(self, j1, j2):
        self.j1 = j1
        self.j2 = j2
        self.cartes = Paquet()
        self.paquet.Paquet()
        self.cartes.distribuer()
        
    def jouer_tour(self):
        while len(self.j1.cartes) > 0 and len(self.j2.cartes) > 0:
            carte_j1 = self.j1.tirer_carte() 
            carte_j2 = self.j2.tirer_carte()
            
    def gerer_bataille (self):
        if len(self.j1.cartes) >= 2 and len(self.j2.cartes) >= 2:
       
            cachee_j1 = self.j1.tirer_carte()
            cachee_j2 = self.j2.tirer_carte()
        
        
            nouvelle_j1 = self.j1.tirer_carte()
            nouvelle_j2 = self.j2.tirer_carte()
        
       
            return nouvelle_j1, nouvelle_j2, [cachee_j1, cachee_j2]
        else:
        
            return None
        
    def jouer_partie(self):
        while not self.est_termine():
            self.jouer_tour()
            
    def lancer_partie(self):
        while not self.est_termine():
            self.jouer_tour()

   
        if len(self.j1.cartes) > 0:
            print(f"Victoire de {self.j1.nom} !")
        else:
            print(f"Victoire de {self.j2.nom} !")
        
        
paquet = Paquet()
paquet.melanger()
main1, main2 = paquet.distribuer()

j1 = joueur("Alice", main1)
j2 = joueur("Bob", main2)

partie = jeu(j1, j2)
partie.lancer_partie()


        

        
        