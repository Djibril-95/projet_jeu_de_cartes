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
    def __init__(self, nom, cartes):
        self.nom = nom
        self.cartes = cartes

    def tirer_carte(self):
        return self.cartes.pop(0)

    def ajouter_cartes(self, cartes_gagnees):
        for c in cartes_gagnees:
            self.cartes.append(c)


class jeu:
    def __init__(self, j1, j2):
        self.j1 = j1
        self.j2 = j2
        self.paquet = Paquet()
        self.paquet.melanger()
        self.pot = []
        self.mode_auto = False
        self.quitter = False

    def est_termine(self):
        return self.quitter or len(self.j1.cartes) == 0 or len(self.j2.cartes) == 0

    def jouer_tour(self):
        if self.est_termine():
            return

        if not self.mode_auto:
            choix = input("Entrée = tour suivant | 'a' = mode auto | 'q' = quitter : ").strip().lower()
            if choix == "q":
                self.quitter = True
                return
            if choix == "a":
                self.mode_auto = True

        carte_j1 = self.j1.tirer_carte()
        carte_j2 = self.j2.tirer_carte()
        self.pot.extend([carte_j1, carte_j2])

        print(f"Tour : {carte_j1} vs {carte_j2} | {self.j1.nom}: {len(self.j1.cartes)} - {self.j2.nom}: {len(self.j2.cartes)}")

        while carte_j1.valeurs == carte_j2.valeurs:
            resultat_bataille = self.gerer_bataille()
            if resultat_bataille is None:
                if len(self.j1.cartes) == 0:
                    self.j2.ajouter_cartes(self.pot)
                else:
                    self.j1.ajouter_cartes(self.pot)
                self.pot = []
                return

            nouvelle_j1, nouvelle_j2, cachees = resultat_bataille
            self.pot.extend(cachees)
            self.pot.extend([nouvelle_j1, nouvelle_j2])
            carte_j1 = nouvelle_j1
            carte_j2 = nouvelle_j2

        if carte_j1.valeurs > carte_j2.valeurs:
            self.j1.ajouter_cartes(self.pot)
        else:
            self.j2.ajouter_cartes(self.pot)

        self.pot = []

    def gerer_bataille(self):
        if len(self.j1.cartes) >= 2 and len(self.j2.cartes) >= 2:
            cachee_j1 = self.j1.tirer_carte()
            cachee_j2 = self.j2.tirer_carte()

            nouvelle_j1 = self.j1.tirer_carte()
            nouvelle_j2 = self.j2.tirer_carte()

            return nouvelle_j1, nouvelle_j2, [cachee_j1, cachee_j2]
        return None

    def lancer_partie(self, max_tours=500):
        choix_depart = input("Choisir le mode ('a' = auto, Entrée = tour par tour, 'q' = quitter) : ").strip().lower()
        if choix_depart == "q":
            print("Partie annulée.")
            return
        if choix_depart == "a":
            self.mode_auto = True

        tours = 0
        while not self.est_termine() and tours < max_tours:
            self.jouer_tour()
            
            tours += 1

        if self.quitter:
            print("Partie quittée.")
        elif len(self.j1.cartes) > len(self.j2.cartes):
            print(f"Victoire de {self.j1.nom} !")
        elif len(self.j2.cartes) > len(self.j1.cartes):
            print(f"Victoire de {self.j2.nom} !")
        else:
            print("Match nul !")


paquet = Paquet()
paquet.melanger()
main1, main2 = paquet.distribuer()

j1 = joueur("Alice", main1)
j2 = joueur("Bob", main2)

partie = jeu(j1, j2)
partie.lancer_partie()