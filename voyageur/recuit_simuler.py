import random, math

def generer_villes(nb_villes, largeur=100, hauteur=100):
    return [(random.uniform(0, largeur), random.uniform(0, hauteur)) for _ in range(nb_villes)]

def distance(v1, v2):
    return math.sqrt((v1[0] - v2[0])**2 + (v1[1] - v2[1])**2)


def calculer_distance_totale(solution, matrice):
    return sum(matrice[solution[i]][solution[(i+1) % len(solution)]] for i in range(len(solution)))

def recuit_simule(matrice, T_init=1000, T_min=1, alpha=0.99, iterations=1000):
    """Recuit simulé pour TSP"""
    n = len(matrice)
    courant = list(range(n))
    random.shuffle(courant)
    meilleur = courant[:]
    d_courant = calculer_distance_totale(courant, matrice)
    d_meilleur = d_courant
    T = T_init

    while T > T_min:
        for _ in range(iterations):
            # Crée un voisin (swap de 2 villes)
            a, b = random.sample(range(n), 2)
            voisin = courant[:]
            voisin[a], voisin[b] = voisin[b], voisin[a]
            d_voisin = calculer_distance_totale(voisin, matrice)

            delta = d_voisin - d_courant

            # Accepter le voisin selon la probabilité de Boltzmann
            if delta < 0 or random.random() < math.exp(-delta / T):
                courant = voisin
                d_courant = d_voisin
                if d_voisin < d_meilleur:
                    meilleur = voisin[:]
                    d_meilleur = d_voisin
                    print(f"Temp={T:.2f} → nouvelle meilleure distance={d_meilleur:.2f}")

        T *= alpha  # Refroidissement progressif

    return meilleur, d_meilleur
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
    meilleur, d = recuit_simule(matrice)
    print("\n=== Résultat : Recuit Simulé ===")
    print(f"Meilleure tournée : {meilleur}")
    print(f"Distance : {d:.2f}")
