import random
import math

# =========================================================
# ! Fonctions utilitaires!
# =========================================================

def generer_taches(nb_taches, duree_min=1, duree_max=20):
    """Génère aléatoirement les durées des tâches"""
    return [random.randint(duree_min, duree_max) for _ in range(nb_taches)]

def evaluer_solution(solution, taches, nb_machines):
    """Retourne le makespan = temps total maximum sur les machines"""
    charges = [0] * nb_machines
    for i, machine in enumerate(solution):
        charges[machine] += taches[i]
    return max(charges)

# =========================================================
# ! Recuit simulé !
# =========================================================

def recuit_simule(taches, nb_machines=3, temp_init=100, temp_min=1, alpha=0.95, iterations=500):
    """
    taches : liste des durées
    nb_machines : nombre de machines
    temp_init : température initiale
    temp_min : température finale
    alpha : taux de refroidissement
    iterations : nombre d'itérations par température
    """

    # Solution initiale aléatoire
    solution_actuelle = [random.randint(0, nb_machines - 1) for _ in range(len(taches))]
    best_solution = solution_actuelle[:]
    best_makespan = evaluer_solution(solution_actuelle, taches, nb_machines)

    temperature = temp_init

    while temperature > temp_min:
        for _ in range(iterations):
            # Générer une solution voisine (changer une tâche de machine)
            voisin = solution_actuelle[:]
            i = random.randint(0, len(voisin) - 1)
            voisin[i] = random.randint(0, nb_machines - 1)

            makespan_actuel = evaluer_solution(solution_actuelle, taches, nb_machines)
            makespan_voisin = evaluer_solution(voisin, taches, nb_machines)

            delta = makespan_voisin - makespan_actuel

            # Si le voisin est meilleur, on l’accepte
            # Sinon, on l’accepte avec une certaine probabilité
            if delta < 0 or random.random() < math.exp(-delta / temperature):
                solution_actuelle = voisin[:]
                if makespan_voisin < best_makespan:
                    best_makespan = makespan_voisin
                    best_solution = voisin[:]

        # Refroidissement progressif
        temperature *= alpha
        print(f"Température={temperature:.2f} | Meilleur makespan={best_makespan}")

    return best_solution, best_makespan

# =========================================================
# ! d’exécution !
# =========================================================

if __name__ == "__main__":
    random.seed(42)
    taches = generer_taches(10)
    print("Durées des tâches :", taches)

    meilleur, best_time = recuit_simule(taches, nb_machines=3, temp_init=100, temp_min=1, alpha=0.9)
    
    print("\n=== Résultat final — Recuit simulé ===")
    print("Meilleure affectation :", meilleur)
    print("Makespan minimal trouvé :", best_time)
