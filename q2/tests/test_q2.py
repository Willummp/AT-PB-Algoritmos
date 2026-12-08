import os
import sys
import unittest

# Permite importar q2.py sem transformar src em pacote
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from q2 import grupos_isolados, kruskal


class TestKruskal(unittest.TestCase):
    def test_exemplo_do_enunciado(self):
        arestas = [
            (8, 1, 2), (5, 1, 3), (9, 2, 3), (11, 2, 4), (7, 3, 4),
            (12, 3, 5), (6, 4, 5), (10, 4, 6), (4, 5, 6), (13, 5, 7),
            (3, 6, 7),
        ]
        uf, selecionadas = kruskal(7, arestas)
        self.assertEqual(uf.grupos, 1)
        self.assertEqual(len(selecionadas), 6)
        self.assertEqual(sum(c for _, _, c, _ in selecionadas), 33)

    def test_rede_desconectada(self):
        arestas = [(4, 1, 2), (3, 2, 3), (6, 6, 7)]
        uf, selecionadas = kruskal(7, arestas)
        self.assertEqual(uf.grupos, 4)
        self.assertEqual(len(selecionadas), 3)
        isolados = grupos_isolados(uf, 7)
        self.assertEqual(len(isolados), 4)
        self.assertEqual(sorted(len(g) for g in isolados), [1, 1, 2, 3])

    def test_custos_iguais(self):
        arestas = [(1, 1, 2), (1, 2, 3), (1, 1, 3)]
        uf, selecionadas = kruskal(3, arestas)
        self.assertEqual(uf.grupos, 1)
        self.assertEqual(len(selecionadas), 2)
        self.assertEqual(sum(c for _, _, c, _ in selecionadas), 2)

    def test_duplicadas_e_laco(self):
        arestas = [(5, 1, 2), (5, 1, 2), (1, 1, 1), (7, 2, 3)]
        uf, selecionadas = kruskal(3, arestas)
        self.assertEqual(uf.grupos, 1)
        self.assertEqual(len(selecionadas), 2)
        self.assertEqual(sum(c for _, _, c, _ in selecionadas), 12)

    def test_consulta_de_conectividade(self):
        arestas = [(1, 1, 2), (1, 3, 4)]
        uf, _ = kruskal(4, arestas)
        self.assertEqual(uf.encontrar(1), uf.encontrar(2))
        self.assertNotEqual(uf.encontrar(1), uf.encontrar(3))


if __name__ == "__main__":
    unittest.main()
