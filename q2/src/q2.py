import sys

from union_find import UnionFind


# Le o arquivo da rede: a primeira linha tem N e M; depois vem M linhas "A B C".
# Retorna N e a lista de arestas como (custo, a, b), pronta para ordenar.
def ler_rede(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        n, m = map(int, arquivo.readline().split())
        arestas = []
        for _ in range(m):
            a, b, c = map(int, arquivo.readline().split())
            arestas.append((c, a, b))
    return n, arestas


# Executa o algoritmo de Kruskal: ordena as arestas pelo custo e vai unindo
# os grupos, guardando as arestas que nao formam ciclo (a arvore geradora minima).
# Retorna o Union-Find final e a lista de arestas selecionadas.
def kruskal(n, arestas):
    uf = UnionFind(n)
    selecionadas = []

    # Ordena pelo custo; empates sao resolvidos por a e b
    for custo, a, b in sorted(arestas):
        if uf.unir(a, b):
            selecionadas.append((a, b, custo, uf.grupos))

    return uf, selecionadas


# Agrupa os municipios pela raiz do Union-Find e devolve a lista de grupos isolados.
def grupos_isolados(uf, n):
    grupos = {}
    for i in range(1, n + 1):
        raiz = uf.encontrar(i)
        if raiz in grupos:
            grupos[raiz].append(i)
        else:
            grupos[raiz] = [i]
    return list(grupos.values())


# Programa principal: le a rede, roda o Kruskal e mostra o resultado.
def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/q2.py rede.txt [a b]")
        return

    n, arestas = ler_rede(sys.argv[1])
    uf, selecionadas = kruskal(n, arestas)

    custo_total = sum(c for _, _, c, _ in selecionadas)
    custo_todas = sum(c for c, _, _ in arestas)

    print("=== CONECTA BRASIL ===")
    print()
    print("Municípios analisados:", n)
    print("Conexões disponíveis:", len(arestas))
    print()
    print("Conexões selecionadas:")
    print()
    for a, b, c, _ in selecionadas:
        print(a, "-", b, "| Custo:", c)
    print()
    print("----------------------------")
    print()
    print("Total de conexões:", len(selecionadas))
    print("Custo total:", custo_total)
    print()
    print("Custo de todas as conexões:", custo_todas)

    if uf.grupos == 1:
        economia = custo_todas - custo_total
        percentual = 100 * economia / custo_todas if custo_todas > 0 else 0
        print("Economia obtida:", economia)
        print("Economia percentual: " + f"{percentual:.2f}".replace(".", ",") + "%")
        print()
        print("Situação: REDE COMPLETAMENTE CONECTADA")
    else:
        print()
        print("Situação: PROJETO INVIÁVEL")
        print("Grupos isolados:")
        for i, grupo in enumerate(grupos_isolados(uf, n), 1):
            print("Grupo", i, ":", " ".join(str(x) for x in grupo))

    # Grava o historico da construcao da rede
    with open("historico.txt", "w", encoding="utf-8") as historico:
        for a, b, c, grupos in selecionadas:
            historico.write("Conexão: " + str(a) + " - " + str(b) + "\n")
            historico.write("Custo: " + str(c) + "\n")
            historico.write("Grupos independentes restantes: " + str(grupos) + "\n\n")

    # Consulta opcional de conectividade
    if len(sys.argv) >= 4:
        a = int(sys.argv[2])
        b = int(sys.argv[3])
        print()
        print("Consulta de conectividade:", a, "-", b)
        print("Conectados:", "SIM" if uf.encontrar(a) == uf.encontrar(b) else "NÃO")


if __name__ == "__main__":
    main()
