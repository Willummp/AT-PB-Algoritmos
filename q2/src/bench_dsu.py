import time


class DSU_Naive:
    def __init__(self, n):
        self.pai = list(range(n + 1))

    def encontrar(self, x):
        while self.pai[x] != x:
            x = self.pai[x]
        return x

    def unir(self, a, b):
        raiz_a = self.encontrar(a)
        raiz_b = self.encontrar(b)
        if raiz_a == raiz_b:
            return False
        self.pai[raiz_b] = raiz_a
        return True


class DSU_Otimizada:
    def __init__(self, n):
        self.pai = list(range(n + 1))
        self.tamanho = [1] * (n + 1)

    def encontrar(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.encontrar(self.pai[x])
        return self.pai[x]

    def unir(self, a, b):
        raiz_a = self.encontrar(a)
        raiz_b = self.encontrar(b)
        if raiz_a == raiz_b:
            return False
        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a
        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]
        return True


def medir(classe, n):
    dsu = classe(n)
    inicio = time.perf_counter()

    # Cria uma cadeia longa: 2->1, 3->2, ...
    for i in range(2, n + 1):
        dsu.unir(i, i - 1)

    # Consulta todos os elementos
    for i in range(1, n + 1):
        dsu.encontrar(i)

    return time.perf_counter() - inicio


def main():
    n = 10000
    print("=== BENCHMARK DSU ===")
    print("Nos:", n)

    tempo_naive = medir(DSU_Naive, n)
    tempo_otimizado = medir(DSU_Otimizada, n)

    print("Sem otimizacao (s):", round(tempo_naive, 6))
    print("Com path compression + union by size (s):", round(tempo_otimizado, 6))
    if tempo_otimizado > 0:
        print("Ganho (x):", round(tempo_naive / tempo_otimizado, 2))


if __name__ == "__main__":
    main()
