import sqlite3
import sys
import time

from bloom import BloomFilter


def ler_config(caminho):
    config = {}
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha and not linha.startswith("#"):
                chave, valor = linha.split("=", 1)
                config[chave.strip()] = valor.strip()
    return config


def main():
    caminho_config = sys.argv[1] if len(sys.argv) > 1 else "config_5.txt"
    config = ler_config(caminho_config)

    n = int(config["n"])
    p = float(config["p"])

    # Cria o filtro com o tamanho calculado a partir de n e p
    filtro = BloomFilter(n, p)

    # Abre o SQLite e recria a tabela do historico
    banco = sqlite3.connect(config["banco"])
    banco.execute("PRAGMA journal_mode=OFF")
    banco.execute("PRAGMA synchronous=OFF")
    banco.execute("PRAGMA cache_size=-65536")
    banco.execute("PRAGMA mmap_size=268435456")
    banco.execute("DROP TABLE IF EXISTS historico")
    banco.execute("CREATE TABLE historico (id TEXT PRIMARY KEY)")

    # Le o historico linha por linha e alimenta o filtro e o banco
    inicio_carga = time.perf_counter()
    total_historico = 0
    with open(config["historico"], "r", encoding="utf-8") as arquivo:
        with banco:
            for linha in arquivo:
                item = linha.strip()
                if item:
                    filtro.adicionar(item)
                    banco.execute("INSERT INTO historico (id) VALUES (?)", (item,))
                    total_historico += 1
    fim_carga = time.perf_counter()

    # Processa as consultas e grava a saida
    inicio_consultas = time.perf_counter()
    total = 0
    dispensadas = 0
    definitivas = 0
    alarmes_falsos = 0
    conhecidas = 0
    desconhecidas = 0
    falsos_negativos = 0
    erros_definitivos = 0

    with open(config["consultas"], "r", encoding="utf-8") as consultas, \
         open(config["gabarito"], "r", encoding="utf-8") as gabarito, \
         open(config["saida"], "w", encoding="utf-8", buffering=1024 * 1024) as saida:
        for linha, linha_gabarito in zip(consultas, gabarito):
            item = linha.strip()
            if not item:
                continue

            eh_conhecida = linha_gabarito.strip() == "1"
            total += 1
            if eh_conhecida:
                conhecidas += 1
            else:
                desconhecidas += 1

            if not filtro.pode_existir(item):
                # O filtro garante que o item nao esta no historico
                classificacao = "DEFINITIVAMENTE_DESCONHECIDO"
                verificacao = "DISPENSADA"
                dispensadas += 1
                if eh_conhecida:
                    falsos_negativos += 1
            else:
                # Pode ser um ID do historico ou um alarme falso
                classificacao = "POSSIVELMENTE_CONHECIDO"
                definitivas += 1
                achou = banco.execute(
                    "SELECT 1 FROM historico WHERE id = ? LIMIT 1", (item,)
                ).fetchone()
                if achou:
                    verificacao = "ENCONTRADO"
                    if not eh_conhecida:
                        erros_definitivos += 1
                else:
                    verificacao = "NÃO_ENCONTRADO"
                    if not eh_conhecida:
                        alarmes_falsos += 1
                    else:
                        erros_definitivos += 1

            saida.write(f"{item}\nClassificação: {classificacao}\nVerificação definitiva: {verificacao}\n\n")

    fim_consultas = time.perf_counter()
    banco.close()

    # Calcula as metricas finais
    memoria_mb = sys.getsizeof(filtro.bits) / (1024 * 1024)
    taxa = alarmes_falsos / desconhecidas if desconhecidas > 0 else 0

    print("=== QUESTAO 1 - BLOOM FILTER ===")
    print("Configuracao:", caminho_config)
    print("n esperado:", n)
    print("p desejado:", p)
    print("m (bits):", filtro.m)
    print("k (hashes):", filtro.k)
    print("p teorico:", round(filtro.p_teorico, 6))
    print("IDs carregados:", total_historico)
    print("Memoria da estrutura (MB):", round(memoria_mb, 3))
    print("Tempo de carga (s):", round(fim_carga - inicio_carga, 3))
    print("Tempo de consultas (s):", round(fim_consultas - inicio_consultas, 3))
    print("Consultas processadas:", total)
    print("Consultas dispensadas:", dispensadas)
    print("Verificacoes definitivas:", definitivas)
    print("Alarmes falsos:", alarmes_falsos)
    print("Consultas conhecidas:", conhecidas)
    print("Consultas desconhecidas:", desconhecidas)
    print("Falsos negativos:", falsos_negativos)
    print("Erros definitivos:", erros_definitivos)
    print("Taxa observada de FPR:", round(taxa, 6))
    print("Taxa observada de FPR (%):", round(taxa * 100, 4))


if __name__ == "__main__":
    main()
