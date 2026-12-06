# Projeto de Bloco — Algoritmos e Estruturas de Dados

**Aluno:** Lucas Ferreira
**Disciplina:** Projeto de Bloco — Algoritmos e Estruturas de Dados
**Entrega:** AT (Projeto Final)

## Status

| Questão | Tema | Status |
|---|---|---|
| Q1 | Bloom filter + SQLite (Operação Sentinela) | Concluída |
| Q2 | MST com Kruskal + DSU (Operação Conecta Brasil) | Pendente |

## Estrutura

```text
q1/
  src/
    bloom.py            Bloom filter implementado do zero
    q1.py               programa principal (carga, consultas, métricas)
    gerar_dados.py      gera historico.txt, consultas.txt e gabarito.txt
  scripts/
    rodar.sh            gera os dados e roda as três configurações
    build_pdf.sh        gera o relatório em PDF
  docs/
    relatorio_q1.md     fonte do relatório
    relatorio_q1.pdf    relatório técnico da Q1
  evidencias/           resumos reais das execuções
  config_5.txt          configuração com FPR desejado de 5%
  config_1.txt          configuração com FPR desejado de 1%
  config_01.txt         configuração com FPR desejado de 0,1%
  README.md
```

## Q1 — execução rápida

Requisito: Python 3.10 ou superior. Só biblioteca padrão, sem `pip install`.

```bash
cd q1
python3 src/gerar_dados.py
python3 src/q1.py config_5.txt
python3 src/q1.py config_1.txt
python3 src/q1.py config_01.txt
```

Ou tudo de uma vez:

```bash
cd q1
bash scripts/rodar.sh
```

Os dados gerados ficam em `q1/dados/` e não são versionados. Os scripts de geração são a fonte reproduzível dos conjuntos de teste, como pede o enunciado.

## Resultados

Tabela preenchida após a execução real das três configurações:

| Métrica | 5% | 1% | 0,1% |
|---|---:|---:|---:|
| Memória da estrutura | 1,487 MB | 2,285 MB | 3,428 MB |
| Tempo de carga | 11,471 s | 13,843 s | 15,213 s |
| Tempo de consultas | 8,332 s | 6,529 s | 8,580 s |
| Consultas dispensadas | 237.371 | 247.473 | 249.765 |
| Verificações definitivas | 262.629 | 252.527 | 250.235 |
| Alarmes falsos | 12.629 | 2.527 | 235 |
| Taxa observada de FPR | 5,0516% | 1,0108% | 0,0940% |
| Falsos negativos | 0 | 0 | 0 |

## Relatório

O relatório técnico completo está em [`q1/docs/relatorio_q1.pdf`](q1/docs/relatorio_q1.pdf).

## Observação sobre a Q2

A Q2 será adicionada depois, conforme orientação. O repositório já está estruturado para receber a pasta `q2/`.
