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
  bloom.py            Bloom filter implementado do zero
  q1.py               programa principal (carga, consultas, métricas)
  gerar_dados.py      gera historico.txt, consultas.txt e gabarito.txt
  config_5.txt        configuração com FPR desejado de 5%
  config_1.txt        configuração com FPR desejado de 1%
  config_01.txt       configuração com FPR desejado de 0,1%
  rodar.sh            gera os dados e roda as três configurações
  relatorio_q1.pdf    relatório técnico da Q1
```

## Q1 — execução rápida

Requisito: Python 3.10 ou superior. Só biblioteca padrão, sem `pip install`.

```bash
cd q1
python3 gerar_dados.py
python3 q1.py config_5.txt
python3 q1.py config_1.txt
python3 q1.py config_01.txt
```

Ou tudo de uma vez:

```bash
cd q1
bash rodar.sh
```

Os dados gerados ficam em `q1/dados/` e não são versionados. Os scripts de geração são a fonte reproduzível dos conjuntos de teste, como pede o enunciado.

## Resultados

Tabela preenchida após a execução real das três configurações:

| Métrica | 5% | 1% | 0,1% |
|---|---:|---:|---:|
| Memória da estrutura | a preencher | a preencher | a preencher |
| Tempo de carga | a preencher | a preencher | a preencher |
| Tempo de consultas | a preencher | a preencher | a preencher |
| Consultas dispensadas | a preencher | a preencher | a preencher |
| Verificações definitivas | a preencher | a preencher | a preencher |
| Alarmes falsos | a preencher | a preencher | a preencher |
| Taxa observada de FPR | a preencher | a preencher | a preencher |
| Falsos negativos | a preencher | a preencher | a preencher |

## Relatório

O relatório técnico completo está em [`q1/relatorio_q1.pdf`](q1/relatorio_q1.pdf).

## Observação sobre a Q2

A Q2 será adicionada depois, conforme orientação. O repositório já está estruturado para receber a pasta `q2/`.
