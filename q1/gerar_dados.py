import os
import random

N = 2_000_000
Q = 500_000
PASTA = "dados"

os.makedirs(PASTA, exist_ok=True)
random.seed(42)

# Historico: IDs unicos de 0 ate N-1
with open(PASTA + "/historico.txt", "w", encoding="utf-8") as arquivo:
    for i in range(N):
        arquivo.write("USR-%08X\n" % i)

# Consultas: metade conhecida (tirada do historico) e metade desconhecida
with open(PASTA + "/consultas.txt", "w", encoding="utf-8") as consultas, \
     open(PASTA + "/gabarito.txt", "w", encoding="utf-8") as gabarito:
    for i in range(Q // 2):
        conhecido = random.randrange(N)
        consultas.write("USR-%08X\n" % conhecido)
        gabarito.write("1\n")

        desconhecido = 3_000_000 + i
        consultas.write("USR-%08X\n" % desconhecido)
        gabarito.write("0\n")

print("Historico:", N, "IDs")
print("Consultas:", Q)
print("Pasta:", PASTA)
