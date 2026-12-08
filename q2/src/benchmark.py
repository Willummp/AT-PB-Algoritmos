import sys
import time
import tracemalloc

from q2 import kruskal, ler_rede
from union_find import UnionFind


# Encontra a raiz de x subindo a arvore (versao sem compressao).
def uf_encontrar_simples(pai, x):
    while pai[x] != x:
        x = pai[x]
    return x


# Junta os grupos de a e b pendurando a raiz de b na raiz de a (versao sem otimizacao).
def uf_unir_simples(pai, a, b):
    raiz_a = uf_encontrar_simples(pai, a)
    raiz_b = uf_encontrar_simples(pai, b)
    if raiz_a == raiz_b:
        return False
    pai[raiz_b] = raiz_a
    return True


# Monta a cadeia 2->1, 3->2, ... e mede o tempo usando a versao simples.
def medir_simples(n):
    pai = list(range(n + 1))
    inicio = time.perf_counter()

    for i in range(2, n + 1):
        uf_unir_simples(pai, i, i - 1)

    for i in range(1, n + 1):
        uf_encontrar_simples(pai, i)

    return time.perf_counter() - inicio


# Monta a mesma cadeia e mede o tempo usando a classe UnionFind do q2.
def medir_otimizado(n):
    uf = UnionFind(n)
    inicio = time.perf_counter()

    for i in range(2, n + 1):
        uf.unir(i, i - 1)

    for i in range(1, n + 1):
        uf.encontrar(i)

    return time.perf_counter() - inicio


# Compara as duas versoes do Union-Find e mostra o ganho de tempo.
def benchmark_union_find():
    n = 10000
    print("=== BENCHMARK UNION-FIND ===")
    print("Nos:", n)

    tempo_simples = medir_simples(n)
    tempo_otimizado = medir_otimizado(n)

    print("Sem otimizacao (s):", round(tempo_simples, 6))
    print("Com path compression + union by size (s):", round(tempo_otimizado, 6))
    if tempo_otimizado > 0:
        print("Ganho (x):", round(tempo_simples / tempo_otimizado, 2))


# Mede tempo e pico de memoria de ler a rede e rodar o Kruskal em um arquivo.
def benchmark_rede(caminho):
    tracemalloc.start()
    inicio = time.perf_counter()
    n, arestas = ler_rede(caminho)
    uf, selecionadas = kruskal(n, arestas)
    fim = time.perf_counter()
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    custo_total = sum(c for _, _, c, _ in selecionadas)
    custo_todas = sum(c for c, _, _ in arestas)

    print("=== BENCHMARK Q2 ===")
    print("Arquivo:", caminho)
    print("Municipios:", n)
    print("Conexoes disponiveis:", len(arestas))
    print("Tempo total (s):", round(fim - inicio, 6))
    print("Memoria pico (MB):", round(pico / (1024 * 1024), 3))
    print("Conexoes selecionadas:", len(selecionadas))
    print("Custo final:", custo_total)
    print("Conexoes descartadas:", len(arestas) - len(selecionadas))
    print("Custo de todas:", custo_todas)
    print("Situacao:", "CONECTADA" if uf.grupos == 1 else "INVIAVEL")
    print("Grupos restantes:", uf.grupos)


# Escolhe o modo: --union-find compara as versoes; qualquer outro argumento e um arquivo de rede.
def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python3 src/benchmark.py rede.txt       # tempo e memoria de uma rede")
        print("  python3 src/benchmark.py --union-find   # compara Union-Find sem/com otimizacoes")
        return

    if sys.argv[1] == "--union-find":
        benchmark_union_find()
    else:
        benchmark_rede(sys.argv[1])


if __name__ == "__main__":
    main()
