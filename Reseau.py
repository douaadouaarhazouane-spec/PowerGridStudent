
from Terrain import Terrain, Case
from StrategieReseau import StrategieReseau, StrategieReseauAuto

class Reseau:
    def __init__(self):
        self.strat = StrategieReseauAuto()
        self.noeuds = {}
        self.arcs = []

        self.noeud_entree = -1

    def definir_entree(self, n: int) -> None:
        if n in self.noeuds.keys():
            self.noeud_entree = n
        else:
            self.noeud_entree = -1

    def ajouter_noeud(self, n: int, coords: tuple[int, int]):
        if n >= 0:
            self.noeuds[n] = coords

    def ajouter_arc(self, n1: int, n2: int) -> None:
        if n1 > n2:
            tmp = n2
            n2 = n1
            n1 = tmp
        if n1 not in self.noeuds.keys() or n2 not in self.noeuds.keys():
            return
        if (n1, n2) not in self.arcs:
            self.arcs.append((n1, n2))

    def set_strategie(self, strat: StrategieReseau):
        self.strat = strat

    def valider_reseau(self) -> bool:
        """
        Valide la structure du réseau :
        - il doit y avoir au moins un noeud ;
        - le noeud d'entrée doit être défini et exister ;
        - tous les arcs doivent relier des noeuds existants ;
        - tous les noeuds doivent être accessibles depuis l'entrée
          (graphe connexe par rapport à l'entrée).
        """
        # Au moins un noeud
        if not self.noeuds:
            return False

        # Entrée valide
        if self.noeud_entree not in self.noeuds:
            return False

        # Construire la liste d'adjacence et vérifier au passage les arcs
        adj: dict[int, set[int]] = {n: set() for n in self.noeuds.keys()}
        for n1, n2 in self.arcs:
            if n1 not in self.noeuds or n2 not in self.noeuds:
                # Arc vers un noeud inexistant → réseau invalide
                return False
            adj[n1].add(n2)
            adj[n2].add(n1)

        # Parcours en profondeur (ou largeur) depuis l'entrée
        visites = set()
        pile = [self.noeud_entree]

        while pile:
            n = pile.pop()
            if n in visites:
                continue
            visites.add(n)
            for voisin in adj[n]:
                if voisin not in visites:
                    pile.append(voisin)

        # Tous les noeuds doivent être atteints
        return len(visites) == len(self.noeuds)

    def valider_distribution(self, t: Terrain) -> bool:
        """
        Vérifie que tous les clients du terrain sont "couverts"
        par des noeuds du réseau.

        On considère que :
        - chaque case Case.CLIENT doit avoir un noeud du réseau
          exactement sur ses coordonnées.
        """
        # Récupérer toutes les coordonnées de clients sur le terrain
        clients = []
        for lig, ligne in enumerate(t.cases):
            for col, c in enumerate(ligne):
                if c == Case.CLIENT:
                    clients.append((lig, col))

        # Ensemble des coordonnées de noeuds
        coords_noeuds = set(self.noeuds.values())

        # Chaque client doit être à une position de noeud
        for coord_client in clients:
            if coord_client not in coords_noeuds:
                return False

        return True

    def configurer(self, t: Terrain):
        self.noeud_entree, self.noeuds, self.arcs  = self.strat.configurer(t)

    def afficher(self) -> None:
        """
        Affiche une représentation textuelle simple du réseau :
        - noeud d'entrée
        - liste des noeuds avec leurs coordonnées
        - liste des arcs
        """
        print("=== Réseau ===")
        print(f"Noeud d'entrée : {self.noeud_entree}")
        print("Noeuds :")
        for n, coord in self.noeuds.items():
            print(f"  {n} -> {coord}")
        print("Arcs :")
        for n1, n2 in self.arcs:
            print(f"  ({n1}, {n2})")
        print("================")

    def afficher_avec_terrain(self, t: Terrain) -> None:
        for ligne, l in enumerate(t.cases):
            for colonne, c in enumerate(l):
                if (ligne, colonne) not in self.noeuds.values():
                    if c == Case.OBSTACLE:
                        print("X", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("~", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
                else:
                    if c == Case.OBSTACLE:
                        print("T", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("+", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
            print()

    def calculer_cout(self, t: Terrain) -> float:
        cout = 0
        for _ in self.arcs:
            cout += 1.5
        for n in self.noeuds.values():
            if t[n[0]][n[1]] == Case.OBSTACLE:
                cout += 2
            else:
                cout += 1
        return cout

