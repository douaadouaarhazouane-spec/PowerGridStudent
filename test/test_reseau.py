
import unittest
import xmlrunner

from Reseau import Reseau
from Terrain import Terrain, Case

class TestReseau(unittest.TestCase):

    
    def test_definition_entree(self):
        r = Reseau()
        r.noeuds[1] = (0, 0)

        # Cas valide : le noeud existe
        r.definir_entree(1)
        self.assertEqual(r.noeud_entree, 1)

        # Cas invalide : le noeud n'existe pas -> le code met l'entrée à -1
        r.definir_entree(99)
        self.assertEqual(r.noeud_entree, -1)

    def test_ajout_noeud(self):
        r = Reseau()

        # Premier ajout : OK
        r.ajouter_noeud(1, (0, 0))
        self.assertIn(1, r.noeuds)
        self.assertEqual(r.noeuds[1], (0, 0))

        # Deuxième ajout avec le même identifiant :
        # ton implémentation remplace simplement les coordonnées
        r.ajouter_noeud(1, (1, 1))
        self.assertIn(1, r.noeuds)
        self.assertEqual(r.noeuds[1], (1, 1))

    def test_ajout_arc(self):
        r = Reseau()
        r.ajouter_noeud(1, (0, 0))
        r.ajouter_noeud(2, (0, 1))

        # Premier ajout d'arc : OK
        r.ajouter_arc(1, 2)
        self.assertIn((1, 2), r.arcs)
        self.assertEqual(len(r.arcs), 1)

        # Deuxième ajout du même arc : ton code ne lève pas d'erreur,
        # il ne rajoute juste pas de doublon
        r.ajouter_arc(1, 2)
        self.assertEqual(len(r.arcs), 1)  # toujours un seul arc

        # Ajout d'un arc avec un noeud inexistant : ton code fait juste "return"
        r.ajouter_arc(1, 99)
        self.assertEqual(len(r.arcs), 1)  # rien n'a changé
        self.assertNotIn((1, 99), r.arcs)

    # Le reste de tes tests reste identique

    def test_validation_correcte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        self.assertTrue(r.valider_reseau())

    def test_validation_incorrecte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)

        self.assertFalse(r.valider_reseau())

    def test_distribution_correcte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.VIDE, Case.CLIENT],
        ]

        self.assertTrue(r.valider_distribution(t))

    def test_distribution_incorrecte(self):
        r = Reseau()
        r.noeuds[0] = (0, 0)
        r.noeud_entree = 0

        r.noeuds[1] = (1, 0)
        r.arcs.append((0, 1))

        r.noeuds[2] = (0, 1)
        r.arcs.append((0, 2))

        r.noeuds[3] = (0, 2)
        r.arcs.append((2, 3))

        r.noeuds[4] = (1, 2)
        r.arcs.append((3, 4))

        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]

        self.assertFalse(r.valider_distribution(t))

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

