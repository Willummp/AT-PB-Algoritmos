# Projeto de Bloco — Algoritmos e Estruturas de Dados

**Aluno:** Lucas Ferreira
**Disciplina:** Projeto de Bloco — Algoritmos e Estruturas de Dados
**Entrega:** AT (Projeto Final)

## Status

| Questão | Tema | Status |
|---|---|---|
| Q1 | Bloom filter + SQLite (Operação Sentinela) | Concluída |
| Q2 | MST com Kruskal + DSU (Operação Conecta Brasil) | Concluída |

## Estrutura

```text
q1/
  src/            bloom.py, q1.py, gerar_dados.py
  scripts/        rodar.sh, build_pdf.sh
  docs/           relatorio_q1.md, relatorio_q1.pdf
  evidencias/     resumos reais das três execuções
  config_*.txt    configurações de FPR
q2/
  src/            q2.py, gerar_redes.py, benchmark.py, bench_dsu.py
  scripts/        rodar.sh, build_pdf.sh
  docs/           relatorio_q2.md, relatorio_q2.pdf
  testes/         test_q2.py
  exemplos/       rede_exemplo.txt
  evidencias/     saídas dos cenários, benchmarks e testes
```

## Q1 — execução rápida

```bash
cd q1
python3 src/gerar_dados.py
python3 src/q1.py config_5.txt
python3 src/q1.py config_1.txt
python3 src/q1.py config_01.txt
```

Ou:

```bash
cd q1
bash scripts/rodar.sh
```

| Métrica | 5% | 1% | 0,1% |
|---|---:|---:|---:|
| Memória da estrutura | 1,487 MB | 2,285 MB | 3,428 MB |
| Tempo de carga | 25,514 s | 31,879 s | 33,378 s |
| Tempo de consultas | 19,206 s | 18,336 s | 18,719 s |
| Consultas dispensadas | 237.371 | 247.473 | 249.765 |
| Verificações definitivas | 262.629 | 252.527 | 250.235 |
| Alarmes falsos | 12.629 | 2.527 | 235 |
| Taxa observada de FPR | 5,0516% | 1,0108% | 0,0940% |
| Falsos negativos | 0 | 0 | 0 |

Relatório: [`q1/docs/relatorio_q1.pdf`](q1/docs/relatorio_q1.pdf)

## Q2 — execução rápida

```bash
cd q2
python3 src/q2.py exemplos/rede_exemplo.txt
python3 src/gerar_redes.py
python3 src/benchmark.py dados/rede_C.txt
python3 -m unittest discover -s tests -v
```

Ou:

```bash
cd q2
bash scripts/rodar.sh
```

| Cenário | N | M | Tempo (s) | Memória (MB) | Selecionadas | Custo final | Descartadas |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Pequena | 100 | 500 | 0,002398 | 0,181 | 99 | 10.003 | 401 |
| B — Regional | 5.000 | 25.000 | 0,147150 | 4,576 | 4.999 | 598.121 | 20.001 |
| C — Nacional | 50.000 | 250.000 | 1,870942 | 46,489 | 49.999 | 6.038.721 | 200.001 |

Relatório: [`q2/docs/relatorio_q2.pdf`](q2/docs/relatorio_q2.pdf)

## Observações

- Só biblioteca padrão do Python; nenhum `pip install`.
- Os dados de entrada são gerados pelos scripts (`gerar_dados.py` e `gerar_redes.py`) e não são versionados.
- A Q1 usa Bloom filter + SQLite; a Q2 usa Kruskal + DSU com path compression e union by size.
- Os tempos foram medidos no filesystem nativo do WSL2 (ext4); rodar em `/mnt/c` aumenta o tempo de I/O, mas não altera os resultados.
- A Q1 usa SQLite com índice `TEXT PRIMARY KEY`; a Q2 não usa SQLite.
- Para rodar arquivos `.txt` do professor, inclusive arquivos grandes, veja as seções específicas em [`q1/README.md`](q1/README.md) e [`q2/README.md`](q2/README.md).
