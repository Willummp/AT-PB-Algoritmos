import sys
import time
import tracemalloc

from q2 import kruskal, ler_rede


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/benchmark.py rede.txt")
        return

    caminho = sys.argv[1]

    # Mede tempo e memoria do carregamento + Kruskal
    tracemalloc.start()
    inicio = time.perf_counter()
    n, arestas = ler_rede(caminho)
    dsu, selecionadas = kruskal(n, arestas)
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
    print("Situacao:", "CONECTADA" if dsu.grupos == 1 else "INVIAVEL")
    print("Grupos restantes:", dsu.grupos)


if __name__ == "__main__":
    main()
