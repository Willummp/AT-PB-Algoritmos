import hashlib
import math


class BloomFilter:
    def __init__(self, n, p):
        # Calcula a quantidade de bits (m) e de hashes (k)
        self.m = max(1, int(-n * math.log(p) / (math.log(2) ** 2)))
        self.k = max(1, int(round((self.m / n) * math.log(2))))
        self.bits = bytearray((self.m + 7) // 8)
        # Taxa teorica usando o k arredondado
        self.p_teorico = (1 - math.exp(-self.k * n / self.m)) ** self.k

    def posicoes(self, item):
        # Um unico SHA-256 gera duas metades; o double hashing gera k posicoes
        resumo = hashlib.sha256(item.encode("utf-8")).digest()
        h1 = int.from_bytes(resumo[:8], "little")
        h2 = int.from_bytes(resumo[8:16], "little") | 1
        for i in range(self.k):
            yield (h1 + i * h2) % self.m

    def adicionar(self, item):
        # Acende os k bits correspondentes ao item
        for pos in self.posicoes(item):
            self.bits[pos // 8] |= 1 << (pos % 8)

    def pode_existir(self, item):
        # Se qualquer bit estiver apagado, o item com certeza nao foi inserido
        for pos in self.posicoes(item):
            if self.bits[pos // 8] & (1 << (pos % 8)):
                continue
            else:
                return False
        return True
