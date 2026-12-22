"""
Test de Dijkstra et A* sur la grille 20 x 20 de grid.py.
Lancer depuis n'importe où : python task1/main.py
"""

import os

from grid import create_grid, show_grid
from dijkstra import dijkstra
from astar import astar

# Dossier du script : les images sont enregistrées à côté de main.py
DOSSIER = os.path.dirname(os.path.abspath(__file__))


# def tester_cas_limites(grid):
#     """Quelques vérifications rapides sur des cas particuliers."""
#     # Départ = arrivée : chemin d'une seule cellule, longueur 0
#     chemin, longueur, _ = dijkstra(grid, (0, 0), (0, 0))
#     assert chemin == [(0, 0)] and longueur == 0

#     # Arrivée sur un mur : aucun chemin
#     chemin, longueur, _ = dijkstra(grid, (0, 0), (5, 2))
#     assert chemin is None and longueur is None

#     # Arrivée hors de la grille : aucun chemin
#     chemin, longueur, _ = dijkstra(grid, (0, 0), (25, 25))
#     assert chemin is None

#     # Arrivée enfermée par des murs : aucun chemin
#     grille_fermee = grid.copy()
#     grille_fermee[16, 16:19] = 1
#     grille_fermee[18, 16:19] = 1
#     grille_fermee[17, 16] = 1
#     grille_fermee[17, 18] = 1
#     chemin, longueur, visitees = dijkstra(grille_fermee, (2, 2), (17, 17))
#     assert chemin is None
#     print(f"Arrivée enfermée : aucun chemin ({visitees} cellules visitées)")

#     print("Cas limites : OK")


# def verifier_chemin(grid, chemin, start, goal):
#     """Vérifie que le chemin est valide : bonnes extrémités, pas de mur, pas de saut."""
#     assert chemin[0] == start and chemin[-1] == goal
#     for (l1, c1), (l2, c2) in zip(chemin, chemin[1:]):
#         assert abs(l1 - l2) + abs(c1 - c2) == 1, "Saut entre deux cellules"
#     for cellule in chemin:
#         assert grid[cellule] == 0, f"Le chemin traverse un mur en {cellule}"


def main():
    grid, start, goal = create_grid()
    print("Grille :", grid.shape, "| murs :", grid.sum())
    print("Départ :", start, "| arrivée :", goal)

    chemin, longueur, nb_visitees = dijkstra(grid, start, goal)

    # if chemin is None:
    #     print("Aucun chemin trouvé.")
    #     show_grid(grid, start, goal, title="Dijkstra : aucun chemin",
    #               filename=os.path.join(DOSSIER, "dijkstra_chemin.png"))
    #     return

    # verifier_chemin(grid, chemin, start, goal)
    # print("Longueur du chemin :", longueur, "déplacements")
    # print("Cellules visitées  :", nb_visitees)
    # print("Chemin :", chemin)

    # tester_cas_limites(grid)

    show_grid(grid, start, goal, path=chemin,
              title=f"Dijkstra : longueur {longueur}, {nb_visitees} visitées",
              filename=os.path.join(DOSSIER, "dijkstra_chemin.png"))

    # A* : retourne (chemin, nb_visitees), la longueur se déduit du chemin
    chemin_astar, visitees_astar = astar(grid, start, goal)
    longueur_astar = len(chemin_astar) - 1 if chemin_astar else None

    print("Dijkstra : longueur", longueur, "| cellules visitées :", nb_visitees)
    print("A*       : longueur", longueur_astar, "| cellules visitées :", visitees_astar)

    show_grid(grid, start, goal, path=chemin_astar,
              title=f"A* : longueur {longueur_astar}, {visitees_astar} visitées",
              filename=os.path.join(DOSSIER, "astar_chemin.png"))


if __name__ == "__main__":
    main()
