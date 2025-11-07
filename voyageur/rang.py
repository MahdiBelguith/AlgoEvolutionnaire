import random
import math

# ====================================================
#  Fonctions utilitaires
# ====================================================

def generer_villes(nb_villes, largeur=100, hauteur=100):
    """
    Génère une liste de 'nb_villes' coordonnées (x, y)
    représentant les villes dans un plan 2D.
    """
    return [(random.uniform(0, largeur), random.uniform(0, hauteur)) for _ in range(nb_villes)]


def distance(v1, v2):
    """Calcule la distance euclidienne entre deux villes."""
    return math.sqrt((v1[0] - v2[0]) ** 2 + (v1[1] - v2[1]) ** 2)




def calculer_distance_totale(solution, matrice_distances):
    """
    Calcule la distance totale parcourue dans une tournée (chemin fermé).
    Exemple : 0 → 1 → 2 → ... → 0
    """
    dist = 0
    for i in range(len(solution) - 1):
        dist += matrice_distances[solution[i]][solution[i + 1]]
    dist += matrice_distances[solution[-1]][solution[0]]
    return dist


def creer_population_initiale(taille, n):
    """Crée une population de 'taille' individus (tournées aléatoires)."""
    population = []
    for _ in range(taille):
        ind = list(range(n))
        random.shuffle(ind)
        population.append(ind)
    return population


def fitness(ind, matrice_distances):
    """Calcule le fitness = 1 / distance totale (plus c’est petit, mieux c’est)."""
    d = calculer_distance_totale(ind, matrice_distances)
    return 1 / d if d > 0 else 0


# ====================================================
# ! Sélection par RANG
# ====================================================

def selection_rang(pop, fitnesses):
    """
    Sélectionne un individu selon le *rang* de son fitness.
    - On classe les individus du plus faible au plus fort.
    - Le meilleur a plus de chance d’être sélectionné, mais pas trop dominé.
    """
    ranked = sorted(zip(pop, fitnesses), key=lambda x: x[1])  # tri par fitness croissant
    n = len(pop)

    # Chaque individu reçoit une probabilité proportionnelle à son rang
    total = sum(range(1, n + 1))  # somme des rangs = 1 + 2 + ... + n
    probs = [(i + 1) / total for i in range(n)]  # probas croissantes selon le rang

    # On tire aléatoirement un individu selon ces probabilités
    r = random.random()
    cumul = 0
    for i, p in enumerate(probs):
        cumul += p
        if r <= cumul:
            return ranked[i][0][:]  # on retourne une copie de l’individu
    return ranked[-1][0][:]  # sécurité


# ====================================================
# ! Croisement et Mutation
# ====================================================

def croisement_double(p1, p2):
    """
    Croisement (double point crossover) :
    - On prend un segment du parent1
    - On le place dans le parent2 en gardant l’ordre
    """
    n = len(p1)
    a, b = sorted(random.sample(range(n), 2))
    segment = p1[a:b]
    reste = [x for x in p2 if x not in segment]
    return reste[:a] + segment + reste[a:]


def mutation_inversion(ind):
    """Mutation : on inverse un segment du chemin (2 points aléatoires)."""
    a, b = sorted(random.sample(range(len(ind)), 2))
    ind[a:b] = reversed(ind[a:b])
    return ind


# ====================================================
# ! Algorithme génétique — Sélection par Rang
# ====================================================

def algo_genetique_rang(matrice_distances, taille_pop=100, generations=300,
                        taux_croisement=0.8, taux_mutation=0.2):
    """
    Algorithme génétique utilisant la sélection par rang :
    - Chaque génération : sélection, croisement, mutation
    - Le meilleur individu est sauvegardé
    """

    n = len(matrice_distances)
    population = creer_population_initiale(taille_pop, n)
    meilleur = None
    meilleure_distance = float('inf')

    for g in range(generations):
        # Calcul des fitness de la population actuelle
        fitnesses = [fitness(ind, matrice_distances) for ind in population]
        nouvelle_population = []

        # Création d’une nouvelle génération
        for _ in range(taille_pop // 2):
            p1 = selection_rang(population, fitnesses)
            p2 = selection_rang(population, fitnesses)

            # Croisement
            if random.random() < taux_croisement:
                enfant = croisement_double(p1, p2)
            else:
                enfant = p1[:]

            # Mutation
            if random.random() < taux_mutation:
                enfant = mutation_inversion(enfant)

            nouvelle_population.append(enfant)

        # On remplace l'ancienne population
        population = nouvelle_population

        # Mise à jour du meilleur résultat trouvé
        for ind in population:
            d = calculer_distance_totale(ind, matrice_distances)
            if d < meilleure_distance:
                meilleure_distance = d
                meilleur = ind[:]
                print(f"Génération {g}: Nouvelle meilleure distance = {meilleure_distance:.2f}")

    return meilleur, meilleure_distance


# =================================================================
# ! Exemple : 10 villes aléatoires utilsant la matrice des distances
# ==================================================================
matrice_distances = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 1, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
    [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
    [5, 7, 3, 7, 3, 1, 0, 2, 1, 3],
    [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [5, 2, 3, 4, 7, 10, 3, 10, 15, 0]
]

if __name__ == "__main__":

    matrice = matrice_distances 

    meilleur, meilleure_distance = algo_genetique_rang(matrice, generations=200)

    print("\n=== Résultat : Algorithme Génétique (Sélection par Rang) ===")
    print(f"Meilleure tournée trouvée : {meilleur}")
    print(f"Distance totale : {meilleure_distance:.2f}")
