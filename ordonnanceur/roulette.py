import random
import math

# ====================================================
# ! Données & fonctions de base
# ====================================================

def generer_taches(nb_taches, duree_min=1, duree_max=20):
    """Génère aléatoirement des durées de tâches"""
    return [random.randint(duree_min, duree_max) for _ in range(nb_taches)]

def evaluer_solution(solution, taches, nb_machines):
    """Calcule le makespan (temps total maximal sur une machine)"""
    charges = [0] * nb_machines
    for i, machine in enumerate(solution):
        charges[machine] += taches[i]
    return max(charges)

def fitness(solution, taches, nb_machines):
    """Fitness = inverse du makespan"""
    val = evaluer_solution(solution, taches, nb_machines)
    return 1 / val if val > 0 else 0

def creer_population(taille, nb_taches, nb_machines):
    """Crée une population aléatoire"""
    return [[random.randint(0, nb_machines-1) for _ in range(nb_taches)] for _ in range(taille)]

# ====================================================
# ! Sélection par Roulette
# ====================================================

def selection_roulette(pop, fitnesses):
    total = sum(fitnesses)
    r = random.random()
    cumul = 0
    for i, f in enumerate(fitnesses):
        cumul += f / total
        if r <= cumul:
            return pop[i][:]
    return pop[-1][:]

# ====================================================
# ! Croisement et mutation
# ====================================================

def croisement(p1, p2):
    a, b = sorted(random.sample(range(len(p1)), 2))
    enfant = p1[:a] + p2[a:b] + p1[b:]
    return enfant

def mutation(solution, nb_machines, taux=0.1):
    if random.random() < taux:
        i = random.randint(0, len(solution)-1)
        solution[i] = random.randint(0, nb_machines-1)
    return solution

# ====================================================
# ! Algorithme génétique par roulette
# ====================================================

def algo_genetique_roulette(taches, nb_machines=2, taille_pop=100, generations=200):
    pop = creer_population(taille_pop, len(taches), nb_machines)
    meilleur, meilleur_val = None, float('inf')

    for g in range(generations):
        fitnesses = [fitness(ind, taches, nb_machines) for ind in pop]
        new_pop = []

        for _ in range(taille_pop):
            p1 = selection_roulette(pop, fitnesses)
            p2 = selection_roulette(pop, fitnesses)
            enfant = croisement(p1, p2)
            enfant = mutation(enfant, nb_machines)
            new_pop.append(enfant)

        pop = new_pop

        for ind in pop:
            val = evaluer_solution(ind, taches, nb_machines)
            if val < meilleur_val:
                meilleur, meilleur_val = ind[:], val
                print(f"Génération {g}: Nouveau meilleur makespan = {meilleur_val}")

    return meilleur, meilleur_val


if __name__ == "__main__":
    taches = generer_taches(10)
    print("Durées des tâches :", taches)
    meilleur, val = algo_genetique_roulette(taches)
    print("\n=== Résultat (Génétique Roulette) ===")
    print("Meilleure affectation :", meilleur)
    print("Makespan :", val)
