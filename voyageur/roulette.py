import random
import math

# ====================================================
# ! Fonctions de base (utilitaires)
# ====================================================

def generer_villes(nb_villes, largeur=100, hauteur=100):
    """Génère aléatoirement des villes dans un plan 2D"""
    return [(random.uniform(0, largeur), random.uniform(0, hauteur)) for _ in range(nb_villes)]

def distance(v1, v2):
    """Calcule la distance euclidienne entre deux villes"""
    return math.sqrt((v1[0] - v2[0])**2 + (v1[1] - v2[1])**2)


def calculer_distance_totale(solution, matrice):
    """Calcule la longueur totale d'une tournée"""
    dist = sum(matrice[solution[i]][solution[(i+1) % len(solution)]] for i in range(len(solution)))
    return dist

# ====================================================
# ! Génétique : population, fitness, sélection, croisement, mutation
# ====================================================

def creer_population_initiale(taille_pop, nb_villes):
    population = []
    for _ in range(taille_pop):
        ind = list(range(nb_villes))
        random.shuffle(ind)
        population.append(ind)
    return population

def fitness(ind, matrice):
    """Fitness = 1 / distance"""
    d = calculer_distance_totale(ind, matrice)
    return 1 / d

def selection_roulette(pop, fitnesses):
    """Sélection d’un individu via la roulette"""
    total = sum(fitnesses)
    r = random.random()
    cumul = 0
    for i, f in enumerate(fitnesses):
        cumul += f / total
        if r <= cumul:
            return pop[i][:]
    return pop[-1][:]

def croisement_double(p1, p2):
    """Croisement entre deux parents"""
    n = len(p1)
    a, b = sorted(random.sample(range(n), 2))
    segment = p1[a:b]
    reste = [x for x in p2 if x not in segment]
    return reste[:a] + segment + reste[a:]

def mutation_inversion(ind):
    """Mutation : inversion d’un segment"""
    a, b = sorted(random.sample(range(len(ind)), 2))
    ind[a:b] = reversed(ind[a:b])
    return ind

# ====================================================
# !! Algorithme Génétique principal
# ====================================================

def algo_genetique_roulette(matrice, generations=300, taille_pop=100, taux_croisement=0.8, taux_mutation=0.2):
    population = creer_population_initiale(taille_pop, len(matrice))
    meilleur = None
    meilleure_distance = float('inf')

    for g in range(generations):
        fitnesses = [fitness(ind, matrice) for ind in population]
        nouvelle_pop = []

        for _ in range(taille_pop):
            p1 = selection_roulette(population, fitnesses)
            p2 = selection_roulette(population, fitnesses)

            enfant = croisement_double(p1, p2) if random.random() < taux_croisement else p1[:]
            if random.random() < taux_mutation:
                enfant = mutation_inversion(enfant)
            nouvelle_pop.append(enfant)

        population = nouvelle_pop

        for ind in population:
            d = calculer_distance_totale(ind, matrice)
            if d < meilleure_distance:
                meilleure_distance = d
                meilleur = ind[:]
                print(f"Gen {g}: meilleure distance = {meilleure_distance:.2f}")

    return meilleur, meilleure_distance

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

# ====================================================
# ! Exécution
# ====================================================
if __name__ == "__main__":
    matrice = matrice_distances 
    meilleur, d = algo_genetique_roulette(matrice, generations=200)
    print("\n=== Résultat : Algorithme Génétique ===")
    print(f"Meilleure tournée : {meilleur}")
    print(f"Distance : {d:.2f}")
