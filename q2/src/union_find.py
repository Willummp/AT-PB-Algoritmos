# Union-Find: estrutura que mantem elementos divididos em grupos.
# A classe junta os dados (pai, tamanho, grupos) com as operacoes (encontrar, unir).
class UnionFind:
    # Cria n elementos (1..n), cada um no seu proprio grupo.
    def __init__(self, n):
        self.pai = list(range(n + 1))
        self.tamanho = [1] * (n + 1)
        self.grupos = n

    # Retorna a raiz do grupo de x e liga x direto nela (compressao de caminho).
    def encontrar(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.encontrar(self.pai[x])
        return self.pai[x]

    # Junta os grupos de a e b pendurando a arvore menor na maior (uniao por tamanho).
    # Retorna False se a e b ja estavam no mesmo grupo (a aresta formaria ciclo).
    def unir(self, a, b):
        raiz_a = self.encontrar(a)
        raiz_b = self.encontrar(b)
        if raiz_a == raiz_b:
            return False
        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a
        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]
        self.grupos -= 1
        return True
