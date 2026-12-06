# Q1 — Operação Sentinela

Camada de verificação preliminar com **Bloom filter** e verificação definitiva em **SQLite**.

## Estrutura

```text
q1/
├── src/
│   ├── bloom.py          Bloom filter: cálculo de m e k, inserção e consulta
│   ├── q1.py             carga do histórico, consultas e métricas
│   └── gerar_dados.py    gera historico.txt, consultas.txt e gabarito.txt
├── scripts/
│   ├── rodar.sh          gera os dados e executa as três configurações
│   └── build_pdf.sh      gera docs/relatorio_q1.pdf
├── docs/
│   ├── relatorio_q1.md   fonte do relatório
│   └── relatorio_q1.pdf  relatório técnico
├── evidencias/           resumos reais das três execuções
├── config_5.txt          execução com FPR desejado de 5%
├── config_1.txt          execução com FPR desejado de 1%
├── config_01.txt         execução com FPR desejado de 0,1%
└── README.md
```

Os três `config_*.txt` ficam na raiz de `q1/` de propósito: são os arquivos passados na linha de comando e os nomes aparecem nas evidências.

## Requisitos

- Python 3.10 ou superior.
- Nenhuma biblioteca externa. São usados apenas módulos da biblioteca padrão: `hashlib`, `math`, `sqlite3`, `sys`, `time`, `os` e `random`.

## Como executar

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

O programa deve ser executado de dentro da pasta `q1/`, porque os caminhos dos arquivos de configuração e de dados são relativos.

## Formato da configuração

```text
n=2000000
p=0.05
historico=dados/historico.txt
consultas=dados/consultas.txt
gabarito=dados/gabarito.txt
banco=dados/historico_5.db
saida=dados/saida_5.txt
```

- `n`: quantidade esperada de identificadores no histórico.
- `p`: taxa máxima desejada de falsos positivos.
- `gabarito`: arquivo com `1` para consulta conhecida e `0` para desconhecida. Serve apenas para medir a taxa observada; não é usado para classificar.

## Dados gerados

- `historico.txt`: 2.000.000 de IDs únicos no formato `USR-XXXXXXXX`.
- `consultas.txt`: 500.000 IDs, metade conhecida (sorteada do histórico) e metade desconhecida (faixa disjunta).
- `gabarito.txt`: 500.000 linhas com `1` ou `0`, na mesma ordem das consultas.

A geração é determinística (`random.seed(42)`), então os mesmos arquivos podem ser reproduzidos.

## Saídas

- `dados/saida_5.txt`, `dados/saida_1.txt`, `dados/saida_01.txt`: classificação de cada consulta.
- `dados/resumo_5.txt`, `dados/resumo_1.txt`, `dados/resumo_01.txt`: métricas impressas pelo programa.
- `dados/historico_5.db`, `dados/historico_1.db`, `dados/historico_01.db`: bases SQLite da verificação definitiva.

## Relatório

O relatório técnico está em `docs/relatorio_q1.pdf`. Para gerá-lo novamente:

```bash
bash scripts/build_pdf.sh
```

## O que o programa mede

- memória ocupada pelo vetor de bits (`sys.getsizeof`);
- tempo de carga do histórico (filtro + SQLite);
- tempo das 500.000 consultas (filtro + verificações definitivas + escrita da saída);
- consultas dispensadas da verificação definitiva;
- verificações definitivas realizadas;
- alarmes falsos;
- taxa observada de FPR = alarmes falsos ÷ consultas realmente desconhecidas.

## Garantia principal

O Bloom filter nunca apresenta falso negativo. Se um ID foi inserido no histórico, todos os seus `k` bits estão acesos e a consulta sempre retorna `POSSIVELMENTE_CONHECIDO`. O programa também conta falsos negativos e o valor deve ser sempre `0`.
