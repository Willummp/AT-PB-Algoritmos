import sys


class DSU:
    def __init__(self, n):
        # Cada municipio comeca no seu proprio grupo
        self.pai = list(range(n + 1))
        self.tamanho = [1] * (n + 1)
        self.grupos = n

    def encontrar(self, x):
        # Compressao de caminho: aponta direto para a raiz
        if self.pai[x] != x:
            self.pai[x] = self.encontrar(self.pai[x])
        return self.pai[x]

    def unir(self, a, b):
        # Uniao por tamanho: a arvore menor entra na maior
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


def ler_rede(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        n, m = map(int, arquivo.readline().split())
        arestas = []
        for _ in range(m):
            a, b, c = map(int, arquivo.readline().split())
            arestas.append((c, a, b))
    return n, arestas


def kruskal(n, arestas):
    dsu = DSU(n)
    selecionadas = []

    # Ordena pelo custo; empates sao resolvidos por a e b
    for custo, a, b in sorted(arestas):
        if a == b:
            continue
        if dsu.unir(a, b):
            selecionadas.append((a, b, custo, dsu.grupos))

    return dsu, selecionadas


def grupos_isolados(dsu, n):
    grupos = {}
    for i in range(1, n + 1):
        raiz = dsu.encontrar(i)
        if raiz not in grupos:
            grupos[raiz] = []
        grupos[raiz].append(i)
    return list(grupos.values())


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/q2.py rede.txt [a b]")
        return

    n, arestas = ler_rede(sys.argv[1])
    dsu, selecionadas = kruskal(n, arestas)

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

    if dsu.grupos == 1:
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
        for i, grupo in enumerate(grupos_isolados(dsu, n), 1):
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
        print("Conectados:", "SIM" if dsu.encontrar(a) == dsu.encontrar(b) else "NÃO")


if __name__ == "__main__":
    main()
