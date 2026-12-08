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

## Recebendo arquivos .txt do professor

A Q1 **não recebe um único `rede.txt`**. Ela recebe um arquivo de configuração (`config_*.txt`) que aponta para três entradas:

### Onde colocar os arquivos

- **Histórico/consultas grandes:** `q1/dados/professor/` (a pasta `dados/` é ignorada pelo Git).
- **Config novo:** na raiz de `q1/`, por exemplo `config_professor.txt`.
- Se não quiser copiar, use o caminho do Windows no WSL (`/mnt/c/...`) dentro do config.
- `historico`: um ID por linha;
- `consultas`: um ID por linha;
- `gabarito`: `1` ou `0` por linha, na mesma ordem das consultas.

### Se o professor mandar `historico.txt` e `consultas.txt`

Coloque os arquivos em `q1/dados/professor/` e ajuste `n`, `p` e os nomes no `config_professor.txt`:

```text
n=2000000
p=0.05
historico=dados/professor/historico.txt
consultas=dados/professor/consultas.txt
# gabarito=dados/professor/gabarito.txt
banco=dados/professor/historico.db
saida=dados/professor/saida.txt
```

Rode:

```bash
python3 src/q1.py config_professor.txt
```

Os caminhos no config podem ser relativos à pasta `q1` ou absolutos. No WSL, use `/mnt/c/...` para arquivos que estão no Windows.

O `n` precisa ser o número real de IDs do histórico. Se você subestimar, o filtro fica pequeno e a taxa de falsos positivos sobe; se superestimar, gasta mais memória do que o necessário.

### Se o professor mandar só `consultas.txt` (sem `gabarito.txt`)

O campo `gabarito` agora é opcional em `q1.py`: basta omitir ou comentar a linha `gabarito=` no config (ou deixá-la vazia). O programa classifica todas as consultas normalmente e ainda calcula alarmes falsos e taxa observada de FPR a partir da verificação definitiva no SQLite, exibindo `N/A (sem gabarito)` apenas para falsos negativos e erros definitivos.

### Se o professor mandar um único .txt de 500 MB

Provavelmente é um histórico grande. A Q1 lê o histórico **linha por linha**, então a memória do programa não cresce com o tamanho do arquivo; o Bloom filter é dimensionado por `n` e `p`. Mas existem três cuidados:

1. **Ajuste o `n`** para o número real de IDs. Se o arquivo tem 25 milhões de IDs, use `n=25000000`; o filtro vai ocupar mais memória e o SQLite vai crescer.
2. **O SQLite insere um ID por vez.** No relatório, 2.000.000 de IDs levaram cerca de 25 a 33 segundos de carga. Com 25 milhões, espere vários minutos e um arquivo `.db` de centenas de MB a alguns GB.
3. **A saída de consultas pode ficar enorme.** Cada consulta gera três linhas no arquivo de saída; um arquivo de consultas de 500 MB produziria vários GB de saída.

Se o arquivo for só um lote de consultas, o gargalo passa a ser a saída em disco, não o Bloom filter. Para testar a classificação em volume, use um `saida` em disco com espaço suficiente e acompanhe o crescimento com `ls -lh` ou `df -h`.

### Formato esperado

```text
# historico.txt
USR-00000000
USR-00000001
...

# consultas.txt
USR-00000000
USR-00300000
...

# gabarito.txt
1
0
...
```

Se o arquivo do professor tiver outro formato (CSV, cabeçalho, IDs com outro prefixo), mande as primeiras linhas que eu adapto a leitura.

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
