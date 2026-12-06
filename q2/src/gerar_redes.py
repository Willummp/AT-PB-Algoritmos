import os
import random

PASTA = "dados"


def gerar_conectada(nome, n, m, seed):
    random.seed(seed)
    arestas = []

    # Arvore geradora: garante que a rede seja conectada
    for i in range(2, n + 1):
        j = random.randint(1, i - 1)
        arestas.append((j, i, random.randint(1, 1000)))

    # Arestas extras ate chegar em M
    while len(arestas) < m:
        a = random.randint(1, n)
        b = random.randint(1, n)
        if a == b:
            continue
        arestas.append((a, b, random.randint(1, 1000)))

    random.shuffle(arestas)

    with open(PASTA + "/" + nome + ".txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(str(n) + " " + str(m) + "\n")
        for a, b, c in arestas:
            arquivo.write(str(a) + " " + str(b) + " " + str(c) + "\n")

    print(nome, n, m)


def gerar_desconectada(nome):
    # Duas componentes separadas: 1-5 e 6-10
    n = 10
    arestas = [
        (1, 2, 4), (2, 3, 3), (3, 4, 5), (4, 5, 2),
        (6, 7, 6), (7, 8, 1), (8, 9, 7), (9, 10, 2),
    ]

    with open(PASTA + "/" + nome + ".txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(str(n) + " " + str(len(arestas)) + "\n")
        for a, b, c in arestas:
            arquivo.write(str(a) + " " + str(b) + " " + str(c) + "\n")

    print(nome, n, len(arestas))


def main():
    os.makedirs(PASTA, exist_ok=True)
    gerar_conectada("rede_A", 100, 500, 1)
    gerar_conectada("rede_B", 5000, 25000, 2)
    gerar_conectada("rede_C", 50000, 250000, 3)
    gerar_desconectada("rede_desconectada")


if __name__ == "__main__":
    main()
