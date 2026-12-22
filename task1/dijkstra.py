"""
Algorithme de Dijkstra sur une grille 2D.

Représentation attendue :
- grid  : matrice NumPy 2D (ex. 20 x 20), 0 = cellule libre, 1 = obstacle.
- start : tuple (ligne, colonne) du point de départ.
- goal  : tuple (ligne, colonne) du point d'arrivée.
"""

import heapq

# Les quatre déplacements autorisés : haut, bas, gauche, droite (pas de diagonale)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def get_neighbors(grid, cell):
    """
    Retourne la liste des voisins valides d'une cellule :
    dans les limites de la grille et sans obstacle.
    """
    nb_lignes, nb_colonnes = grid.shape
    ligne, colonne = cell
    voisins = []

    for d_ligne, d_colonne in DIRECTIONS:
        nl = ligne + d_ligne
        nc = colonne + d_colonne

        # Le voisin doit rester dans la grille
        if 0 <= nl < nb_lignes and 0 <= nc < nb_colonnes:
            # Le voisin ne doit pas être un obstacle
            if grid[nl, nc] == 0:
                voisins.append((nl, nc))

    return voisins


def dijkstra(grid, start, goal):
    """
    Implémente Dijkstra sur une grille 2D.
    Retourne le chemin le plus court et sa longueur.

    Valeur de retour : (chemin, longueur, nb_visitees)
    - chemin      : liste de cellules (ligne, colonne) du départ à l'arrivée,
                    ou None si aucun chemin n'existe.
    - longueur    : nombre de déplacements, ou None si aucun chemin n'existe.
    - nb_visitees : nombre de cellules traitées par l'algorithme.
    """
    start = tuple(start)
    goal = tuple(goal)
    nb_lignes, nb_colonnes = grid.shape

    # Cas particulier : départ ou arrivée hors de la grille ou sur un obstacle
    for point in (start, goal):
        ligne, colonne = point
        if not (0 <= ligne < nb_lignes and 0 <= colonne < nb_colonnes):
            return None, None, 0
        if grid[ligne, colonne] == 1:
            return None, None, 0

    # Étape 1 : distance infinie pour toutes les cellules accessibles
    dist = {}
    for ligne in range(nb_lignes):
        for colonne in range(nb_colonnes):
            if grid[ligne, colonne] == 0:
                dist[(ligne, colonne)] = float("inf")

    # Étape 2 : la distance du départ vaut zéro
    dist[start] = 0

    # Prédécesseur de chaque cellule (pour reconstruire le chemin)
    pred = {}

    # Cellules déjà traitées
    visited = set()

    # Étape 3 : file de priorité contenant des couples (distance, cellule)
    file_priorite = []
    heapq.heappush(file_priorite, (0, start))

    while file_priorite:
        # Étape 4 : extraire la cellule de plus petite distance
        distance_courante, current = heapq.heappop(file_priorite)

        # Une cellule peut apparaître plusieurs fois dans la file :
        # si elle a déjà été traitée, on ignore cette ancienne entrée
        if current in visited:
            continue
        visited.add(current)

        # Étape 5 : si on a atteint l'arrivée, on arrête la recherche
        if current == goal:
            break

        # Étape 6 : examiner les quatre voisins
        # (get_neighbors ignore déjà ceux hors grille ou sur un obstacle)
        for neighbor in get_neighbors(grid, current):
            # Étape 7 : ignorer les voisins déjà traités
            if neighbor in visited:
                continue

            # Étape 8 : chaque déplacement coûte 1
            nouvelle_distance = dist[current] + 1

            # Étape 9 : on a trouvé un chemin plus court vers ce voisin
            if nouvelle_distance < dist[neighbor]:
                dist[neighbor] = nouvelle_distance
                pred[neighbor] = current
                # Étape 10 : ajouter le voisin dans la file de priorité
                heapq.heappush(file_priorite, (nouvelle_distance, neighbor))

    # Étape 11 : la boucle s'arrête à l'arrivée ou quand la file est vide
    nb_visitees = len(visited)

    if goal not in visited:
        # La file s'est vidée sans atteindre l'arrivée : aucun chemin
        return None, None, nb_visitees

    chemin = reconstruct_path(pred, start, goal)
    longueur = len(chemin) - 1  # nombre de déplacements = nombre de cellules - 1
    return chemin, longueur, nb_visitees


def reconstruct_path(pred, start, goal):
    """
    Reconstruit le chemin à partir des prédécesseurs.
    Retourne la liste des cellules du départ à l'arrivée, ou None si aucun chemin.
    """
    # Cas où le départ est aussi l'arrivée
    if start == goal:
        return [start]

    # Si l'arrivée n'a pas de prédécesseur, elle n'a jamais été atteinte
    if goal not in pred:
        return None

    # On part de l'arrivée et on remonte les prédécesseurs jusqu'au départ
    chemin = [goal]
    cellule = goal
    while cellule != start:
        cellule = pred[cellule]
        chemin.append(cellule)

    # Le chemin a été construit à l'envers : on l'inverse
    chemin.reverse()
    return chemin
