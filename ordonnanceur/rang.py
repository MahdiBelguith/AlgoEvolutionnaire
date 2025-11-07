import random

# =========================================================
# ! Fonctions utilitaires pour le problème!
# =========================================================

def generer_taches(nb_taches, duree_min=1, duree_max=20):
    """Génère aléatoirement les durées des tâches"""
    return [random.randint(duree_min, duree_max) for _ in range(nb_taches)]

def evaluer_solution(solution, taches, nb_machines):
    """Retourne le makespan = temps total maximum parmi les machines"""
    charges = [0] * nb_machines
    for i, machine in enumerate(solution):
        charges[machine] += taches[i]
    return max(charges)

def fitness(solution, taches, nb_machines):
    """Fitness = 1 / makespan (car on veut minimiser le makespan)"""
    val = evaluer_solution(solution, taches, nb_machines)
    return 1 / val if val > 0 else 0

# =========================================================
# ! Génération initiale, croisement et mutation!
# =========================================================

def creer_population(taille_pop, nb_taches, nb_machines):
    """Crée une population aléatoire"""
    return [[random.randint(0, nb_machines - 1) for _ in range(nb_taches)] for _ in range(taille_pop)]

def croisement(p1, p2):
    """Croisement mono-point entre deux solutions"""
    n = len(p1)
    point = random.randint(1, n - 1)
    return p1[:point] + p2[point:]

def mutation(solution, nb_machines, taux_mutation=0.1):
    """Mutation aléatoire : réaffectation d'une tâche à une autre machine"""
    for i in range(len(solution)):
        if random.random() < taux_mutation:
            solution[i] = random.randint(0, nb_machines - 1)
    return solution

# =========================================================
# ! Sélection par rang!
# =========================================================

def selection_par_rang(population, fitnesses):
    """Attribue une probabilité selon le rang de chaque individu"""
    classement = sorted(list(zip(population, fitnesses)), key=lambda x: x[1])
    n = len(classement)
    # Probabilité selon le rang (plus haut rang = plus de chance)
    proba = [(i + 1) / sum(range(1, n + 1)) for i in range(n)]
    r = random.random()
    cumul = 0
    for i, p in enumerate(proba):
        cumul += p
        if r <= cumul:
            return classement[i][0][:]
    return classement[-1][0][:]

# =========================================================
# ! Algorithme génétique complet!
# =========================================================

def algo_genetique_rang(taches, nb_machines=3, taille_pop=50, generations=200,
                        taux_croisement=0.8, taux_mutation=0.1):
    
    nb_taches = len(taches)
    population = creer_population(taille_pop, nb_taches, nb_machines)
    
    meilleur = None
    meilleur_makespan = float('inf')

    for g in range(generations):
        fitnesses = [fitness(ind, taches, nb_machines) for ind in population]
        nouvelle_population = []

        for _ in range(taille_pop):
            p1 = selection_par_rang(population, fitnesses)
            p2 = selection_par_rang(population, fitnesses)
            
            if random.random() < taux_croisement:
                enfant = croisement(p1, p2)
            else:
                enfant = p1[:]
            
            enfant = mutation(enfant, nb_machines, taux_mutation)
            nouvelle_population.append(enfant)
        
        population = nouvelle_population
        
        # Mise à jour du meilleur individu
        for ind in population:
            m = evaluer_solution(ind, taches, nb_machines)
            if m < meilleur_makespan:
                meilleur_makespan = m
                meilleur = ind[:]
                print(f"Génération {g}: Nouveau meilleur makespan = {meilleur_makespan}")
    
    return meilleur, meilleur_makespan

# =========================================================
# exécution
# =========================================================

if __name__ == "__main__":
    random.seed(42)
    taches = generer_taches(10)
    print("Durées des tâches :", taches)

    meilleur, best_time = algo_genetique_rang(taches, nb_machines=3, generations=100)
    
    print("\n=== Résultat final — Algorithme génétique (sélection par rang) ===")
    print("Meilleure affectation :", meilleur)
    print("Makespan minimal trouvé :", best_time)
