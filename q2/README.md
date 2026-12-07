# Q2 — Operação Conecta Brasil

Seleção de conexões de fibra óptica com **Kruskal** e **Union-Find (DSU)**.

## Estrutura

```text
q2/
├── src/
│   ├── q2.py             DSU + Kruskal + programa principal
│   ├── gerar_redes.py    gera os cenários A, B, C e a rede desconectada
│   ├── benchmark.py      mede tempo e memória de um arquivo
│   └── bench_dsu.py      compara DSU sem e com otimizações
├── scripts/
│   ├── rodar.sh          gera dados, roda exemplos, benchmarks e testes
│   ├── build_pdf.sh      gera docs/relatorio_q2.pdf
│   └── gerar_figuras.py  gera os SVGs das figuras do relatório
├── docs/
│   ├── relatorio_q2.md   fonte do relatório
│   ├── relatorio_q2.pdf  relatório técnico
│   └── figuras/          grafo do exemplo e rede desconectada
├── testes/
│   └── test_q2.py        5 testes automatizados
├── exemplos/
│   └── rede_exemplo.txt  exemplo de 7 municípios e 11 conexões do enunciado
├── evidencias/           saídas reais dos experimentos
└── README.md
```

## Requisitos

- Python 3.10 ou superior.
- Nenhuma biblioteca externa. Apenas `sys`, `time`, `tracemalloc`, `os`, `random` e `unittest`.

## Como executar

```bash
cd q2
python3 src/q2.py exemplos/rede_exemplo.txt
```

O programa imprime o relatório e grava `historico.txt` com a evolução dos grupos.

Para consultar se dois municípios estão conectados:

```bash
python3 src/q2.py exemplos/rede_exemplo.txt 1 7
```

## Formato da entrada

```text
N M
A B C
...
```

- `N`: quantidade de municípios (1 a N).
- `M`: quantidade de conexões disponíveis.
- `A B C`: conexão entre A e B com custo C.

## Como gerar os cenários

```bash
python3 src/gerar_redes.py
```

Gera:

| Arquivo | Municípios | Conexões |
|---|---:|---:|
| `dados/rede_A.txt` | 100 | 500 |
| `dados/rede_B.txt` | 5.000 | 25.000 |
| `dados/rede_C.txt` | 50.000 | 250.000 |
| `dados/rede_desconectada.txt` | 10 | 8 |

## Benchmarks

```bash
python3 src/benchmark.py dados/rede_A.txt
python3 src/benchmark.py dados/rede_B.txt
python3 src/benchmark.py dados/rede_C.txt
```

O benchmark mede o tempo de leitura + Kruskal e o pico de memória com `tracemalloc`.

Para comparar o DSU sem e com otimizações:

```bash
python3 src/bench_dsu.py
```

## Testes

```bash
python3 -m unittest discover -s tests -v
```

Os testes cobrem:

- exemplo do enunciado (7 municípios, custo 33);
- rede desconectada;
- custos iguais;
- conexões duplicadas e laço;
- consulta de conectividade.

## Como funciona

1. Lê as conexões e ordena por custo.
2. Para cada conexão, verifica se os dois municípios já estão no mesmo grupo.
3. Se estiverem, a conexão formaria ciclo e é descartada.
4. Se não estiverem, a conexão é selecionada e os grupos são unidos.
5. No fim, se restar um grupo, a rede é viável; se restarem mais, o programa lista os grupos isolados.

## Complexidade

- Ordenação: `O(M log M)`.
- DSU: `O(M α(N))` amortizado, com path compression + union by size.
- Total: `O(M log M)`.
- Espaço: `O(N + M)` para os vetores do DSU e a lista de arestas.

## Figuras do relatório

As figuras são geradas por `scripts/gerar_figuras.py` em SVG e convertidas para PNG (usado no PDF):

```bash
python3 scripts/gerar_figuras.py
```

Os arquivos finais ficam em `docs/figuras/` e são copiados automaticamente pelo `build_pdf.sh`.

## Relatório

O relatório técnico está em `docs/relatorio_q2.pdf`. Para gerá-lo novamente:

```bash
bash scripts/build_pdf.sh
```
