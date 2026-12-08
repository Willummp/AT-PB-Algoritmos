# Q2 — Operação Conecta Brasil

Seleção de conexões de fibra óptica com **Kruskal** e **Union-Find**.

## Estrutura

```text
q2/
├── src/
│   ├── union_find.py     Union-Find (classe UnionFind)
│   ├── q2.py             Kruskal + programa principal
│   ├── gerar_redes.py    gera os cenários A, B, C e a rede desconectada
│   └── benchmark.py      mede tempo/memória e compara Union-Find sem/com otimizações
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

## Rodando um arquivo .txt do professor

O `q2.py` aceita qualquer arquivo `.txt` no formato da Q2. O nome do arquivo não importa; o que importa é o conteúdo.

### 1. Confira o formato antes de rodar

```bash
head -n 3 rede_professor.txt
wc -l rede_professor.txt
```

A primeira linha deve ser `N M` e depois devem existir exatamente `M` linhas `A B C`:

```text
7 11
1 2 8
1 3 5
2 3 9
...
```

- `wc -l` deve ser `M + 1`.
- Se houver linhas em branco, cabeçalho extra ou o arquivo estiver truncado, o programa falha na leitura.
- Se o separador for vírgula, converta antes: `tr ',' ' ' < arquivo.csv > rede.txt`.

### 2. Onde colocar o arquivo

- **Exemplo pequeno:** `q2/exemplos/` (fica versionado no repositório).
- **Arquivo grande do professor:** `q2/dados/professor/` (a pasta `dados/` é ignorada pelo Git, então você não corre o risco de commitar 500 MB sem querer).
- Se não quiser copiar o arquivo, rode direto pelo caminho do Windows no WSL (`/mnt/c/...`).

Para criar a pasta e mover o arquivo:

```bash
mkdir -p dados/professor
mv ~/Downloads/rede_professor.txt dados/professor/
```

### 3. Rode o programa

```bash
cd q2
python3 src/q2.py dados/professor/rede_professor.txt
```

No WSL, caminhos do Windows começam com `/mnt/c/...`:

```bash
python3 src/q2.py /mnt/c/Users/lucferreir/Downloads/rede_professor.txt
```

Para testar a conectividade entre dois municípios:

```bash
python3 src/q2.py rede_professor.txt 1 7
```

O programa imprime **todas** as conexões selecionadas e grava `historico.txt` na pasta em que foi executado. Para arquivos grandes, redirecione a saída:

```bash
python3 src/q2.py rede_professor.txt > saida.txt
```

### 4. Arquivos grandes (o caso de 500 MB)

O `q2.py` atual carrega **todas as M arestas** na memória antes de ordenar:

```python
arestas = []
for _ in range(m):
    a, b, c = map(int, arquivo.readline().split())
    arestas.append((c, a, b))
```

Em Python, cada aresta não ocupa só 12 bytes: a tupla e os três inteiros adicionam overhead. O próprio benchmark da Q2 mediu **46,489 MB para 250.000 arestas**, o que dá aproximadamente **186 bytes por aresta**.

| M (conexões) | Memória aproximada |
|---:|---:|
| 250.000 | 46,5 MB (medido) |
| 5.000.000 | ~0,9 GB |
| 25.000.000 | ~4,6 GB |
| 40.000.000 | ~7,4 GB |

Um arquivo de 500 MB com linhas de ~20 bytes pode ter 20 a 30 milhões de arestas. Nesse caso, a lista de arestas sozinha passa de 4 GB, e o `sorted(arestas)` cria outra lista de ponteiros e usa memória temporária. Se o WSL não tiver RAM suficiente, o processo é morto pelo sistema operacional (`Killed`, código de saída 137) ou o Python lança `MemoryError`.

Para medir o pico e capturar o erro:

```bash
/usr/bin/time -v python3 src/q2.py rede_professor.txt > saida.txt 2> erro.txt
echo $?
```

- `0`: terminou normalmente.
- `137` ou `Killed`: o sistema matou o processo por falta de memória.
- `MemoryError` no `erro.txt`: o Python tentou alocar e não conseguiu; o traceback costuma apontar para `ler_rede` ou `sorted`.

Isso **não é bug do Union-Find nem do Kruskal**. O Union-Find usa O(N); o gargalo é a lista de M arestas + ordenação em memória. A complexidade O(M log M) de tempo está correta; o problema é a constante de memória do Python.

### 5. Se precisar processar o arquivo de 500 MB

A solução é não carregar todas as arestas de uma vez. O caminho mais simples é ordenar em disco:

```bash
head -n 1 rede_professor.txt > cabecalho.txt
tail -n +2 rede_professor.txt | tr -d '\r' | sort -S 512M -k3,3n -k1,1n -k2,2n > arestas_ordenadas.txt
```

O `sort` usa disco e memória limitada, mas precisa de espaço livre (o arquivo ordenado é outra cópia de ~500 MB, além dos temporários). Depois, seria necessário adaptar o programa para ler `arestas_ordenadas.txt` em streaming, aplicando `union` linha por linha e guardando apenas as arestas selecionadas. O `q2.py` atual não faz isso; ele espera o cabeçalho e todas as arestas de uma vez.

Alternativas:

- **SQLite com índice por custo:** carregar as arestas em uma tabela e ler em ordem, usando disco.
- **Representação compacta:** usar `array('i')` ou outra estrutura de baixo overhead; ajuda, mas ainda é preciso ordenar.
- **Mais RAM:** aumentar o limite do WSL em `.wslconfig` é um paliativo, não resolve o modelo de memória.

Para a entrega atual, o mais provável é que o professor queira justamente a **explicação do limite**: o programa é O(M) em memória e foi validado para 250.000 arestas, não para dezenas de milhões.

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

Para comparar o Union-Find sem e com otimizações:

```bash
python3 src/benchmark.py --union-find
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
- Union-Find: `O(M α(N))` amortizado, com path compression + union by size.
- Total: `O(M log M)`.
- Espaço: `O(N + M)` para os vetores do Union-Find e a lista de arestas.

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
