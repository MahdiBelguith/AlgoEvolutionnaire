import random
from collections import deque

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
# ! Recherche tabou!
# =========================================================

def recherche_tabou(taches, nb_machines=3, taille_tabou=10, iterations=200):
    """Recherche tabou pour le problème d’ordonnancement"""
    
    # Solution initiale
    solution_courante = [random.randint(0, nb_machines - 1) for _ in range(len(taches))]
    meilleur_solution = solution_courante[:]
    meilleur_makespan = evaluer_solution(solution_courante, taches, nb_machines)

    tabou = deque(maxlen=taille_tabou)

    for it in range(iterations):
        voisins = []
        
        # Générer tous les voisins possibles (changer une tâche de machine)
        for i in range(len(taches)):
            for m in range(nb_machines):
                if m != solution_courante[i]:
                    voisin = solution_courante[:]
                    voisin[i] = m
                    if tuple(voisin) not in tabou:
                        voisins.append(voisin)

        # Évaluer les voisins
        evaluations = [(v, evaluer_solution(v, taches, nb_machines)) for v in voisins]
        if not evaluations:
            break

        # Choisir le meilleur voisin non tabou
        meilleur_voisin, val = min(evaluations, key=lambda x: x[1])

        # Mettre à jour la solution
        solution_courante = meilleur_voisin[:]
        tabou.append(tuple(solution_courante))

        # Mise à jour du meilleur global
        if val < meilleur_makespan:
            meilleur_makespan = val
            meilleur_solution = solution_courante[:]
            print(f"Itération {it}: Nouveau meilleur makespan = {meilleur_makespan}")

    return meilleur_solution, meilleur_makespan

# =========================================================
#  ! d’exécution !
# =========================================================

if __name__ == "__main__":
    random.seed(42)
    taches = generer_taches(10)
    print("Durées des tâches :", taches)

    meilleur, best_time = recherche_tabou(taches, nb_machines=3, taille_tabou=7, iterations=100)
    
    print("\n=== Résultat final — Recherche Tabou ===")
    print("Meilleure affectation :", meilleur)
    print("Makespan minimal trouvé :", best_time)
