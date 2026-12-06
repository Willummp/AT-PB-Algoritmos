# Relatório Técnico — Questão 1

## Operação Sentinela: camada de verificação preliminar com Bloom filter

**Aluno:** Lucas Ferreira
**Disciplina:** Projeto de Bloco — Algoritmos e Estruturas de Dados
**Data:** Dezembro de 2026

---

## 1. O problema

A Sentinela Cybersecurity precisa decidir, para cada requisição, se o identificador recebido já apareceu em algum incidente de segurança. O histórico tem **2.000.000 de identificadores únicos** e chegam **500.000 consultas**, sendo a maior parte de identificadores desconhecidos.

Consultar a base principal para todas as requisições é caro. A solução é colocar uma camada de verificação **antes** da base, capaz de descartar com segurança os identificadores que com certeza não estão no histórico. A camada produz duas classificações:

- `DEFINITIVAMENTE_DESCONHECIDO`: o identificador não está no histórico e pode ser descartado;
- `POSSIVELMENTE_CONHECIDO`: o identificador pode estar no histórico e deve ser confirmado na base definitiva.

A regra de segurança é assimétrica:

> Pode haver **falso positivo** (mandar um desconhecido para a verificação definitiva), mas **nunca** pode haver **falso negativo** (descartar um identificador que está no histórico).

## 2. Estratégia adotada

### 2.1 Visão geral

A solução tem duas estruturas:

1. **Bloom filter** em memória, com uma representação compacta dos 2.000.000 de identificadores. É a camada preliminar.
2. **SQLite** em disco, com a tabela `historico` indexada pelo identificador. É a verificação definitiva.

O fluxo é:

```text
consulta
   |
   v
Bloom filter
   |
   +-- algum bit apagado --> DEFINITIVAMENTE_DESCONHECIDO
   |                          (nao consulta o SQLite)
   |
   +-- todos os bits acesos --> POSSIVELMENTE_CONHECIDO
                                |
                                v
                           SQLite (historico)
                                |
                                +-- achou --> ENCONTRADO
                                +-- nao achou --> NAO_ENCONTRADO (alarme falso)
```

### 2.2 O Bloom filter

O Bloom filter é um vetor de `m` bits e `k` funções de hash. Todos os bits começam em `0`.

**Inserção:** para cada identificador, calcula-se `k` posições e acende-se o bit de cada posição.

**Consulta:** calculam-se as mesmas `k` posições:

- se **qualquer** bit estiver apagado, o identificador **nunca foi inserido**;
- se **todos** os bits estiverem acesos, o identificador **pode** ter sido inserido.

A garantia de ausência de falso negativo vem de uma invariável simples: os bits só são acesos, nunca apagados. Se um identificador foi inserido, os seus `k` bits estão acesos para sempre. Logo, ele nunca pode ser classificado como `DEFINITIVAMENTE_DESCONHECIDO`.

Os falsos positivos existem porque outro identificador pode ter aceso as mesmas posições. É o custo aceito pelo enunciado.

### 2.3 Funções de hash

O programa usa **SHA-256** para transformar o identificador em bytes. Do resumo de 32 bytes, são usadas duas metades de 8 bytes:

```python
resumo = hashlib.sha256(item.encode("utf-8")).digest()
h1 = int.from_bytes(resumo[:8], "little")
h2 = int.from_bytes(resumo[8:16], "little") | 1
```

As `k` posições são geradas por **double hashing**:

```text
posicao_i = (h1 + i * h2) mod m,  para i = 0, 1, ..., k - 1
```

Isso evita calcular `k` hashes independentes e mantém a qualidade estatística próxima à de `k` funções independentes. O `| 1` garante que `h2` seja ímpar e diferente de zero, evitando degeneração.

### 2.4 Verificação definitiva

O SQLite guarda os 2.000.000 de identificadores em uma tabela com chave primária:

```sql
CREATE TABLE historico (id TEXT PRIMARY KEY);
```

A chave primária cria um índice B-tree. A consulta é feita apenas quando o filtro responde `POSSIVELMENTE_CONHECIDO`:

```python
achou = banco.execute(
    "SELECT 1 FROM historico WHERE id = ? LIMIT 1", (item,)
).fetchone()
```

Se o identificador existe, o resultado é `ENCONTRADO`. Se não existe, é `NÃO_ENCONTRADO` e o caso é contado como **alarme falso**.

### 2.5 Streaming e uso de memória

O histórico e as consultas são lidos **linha por linha**, com `for linha in arquivo`. O programa não carrega os 2.000.000 de identificadores em um `set` ou `dict`, nem mantém a lista completa em memória. A única estrutura grande em memória é o vetor de bits do filtro.

O SQLite fica em disco; ele é a base definitiva, não a estrutura preliminar. A restrição do enunciado é sobre a classificação preliminar, e ela é respeitada.

### 2.6 Configuração sem alterar o código

Os parâmetros vêm de um arquivo de texto simples:

```text
n=2000000
p=0.05
historico=dados/historico.txt
consultas=dados/consultas.txt
gabarito=dados/gabarito.txt
banco=dados/historico_5.db
saida=dados/saida_5.txt
```

`n` é a quantidade esperada de identificadores e `p` é a taxa máxima desejada de falsos positivos. As três execuções experimentais mudam apenas `p` e os caminhos de saída.

## 3. Dimensionamento

### 3.1 Fórmulas

Para `n` identificadores e taxa desejada `p`, o número de bits é:

```text
m = -n * ln(p) / (ln 2)^2
```

O número de funções de hash é:

```text
k = (m / n) * ln 2
```

Na implementação, `k` é arredondado para o inteiro mais próximo. Com isso, a taxa teórica real passa a ser:

```text
p_real = (1 - e^(-k*n/m))^k
```

### 3.2 Configurações

Para `n = 2.000.000`:

| p desejado | m (bits) | m/8 (bytes) | k | p_real |
|---:|---:|---:|---:|---:|
| 5% | 12.470.448 | 1.558.806 | 4 | 5,0269% |
| 1% | 19.170.116 | 2.396.264 | 7 | 1,0039% |
| 0,1% | 28.755.175 | 3.594.397 | 10 | 0,100002% |

O crescimento é claro: sair de 5% para 0,1% multiplica a memória por aproximadamente 2,3 e o número de hashes por 2,5. Não existe almoço grátis: menos falsos positivos custam mais bits e mais processamento por consulta.

### 3.3 Comparação com guardar tudo

Um `set` com 2.000.000 de strings de 12 caracteres ocupa centenas de megabytes, porque cada string tem cabeçalho, conteúdo e entrada na tabela de hash. O filtro de 0,1% ocupa cerca de **3,43 MiB**. É essa diferença que permite manter a camada preliminar na memória e deixar o histórico completo no disco.

## 4. Análise de complexidade

### 4.1 Tempo

- **Inserção:** `O(k)`, porque calcula `k` posições e acessa `k` bits.
- **Consulta no filtro:** `O(k)`, pelo mesmo motivo.
- **Verificação definitiva:** `O(log N)` por consulta no índice B-tree do SQLite, onde `N` é o número de registros.

Como `k` é 4, 7 ou 10 nas configurações exigidas, o custo do filtro é praticamente constante. O custo total do processamento é:

```text
O(N * k + Q * k + V * log N)
```

em que `N` é o tamanho do histórico, `Q` é o número de consultas e `V` é o número de verificações definitivas. `V` depende da taxa de falsos positivos e da fração de consultas conhecidas.

### 4.2 Espaço

O filtro ocupa `m` bits, ou `m/8` bytes. Como `m` é proporcional a `n`, a complexidade espacial é `O(n)`, com a constante definida por `p`. O SQLite ocupa `O(N)` em disco, mas não conta como memória da estrutura preliminar.

### 4.3 Comparação com alternativas

| Estrutura | Memória | Falso negativo | Remoção | Consulta |
|---|---|---|---|---|
| `set`/`dict` | alta | não | sim | O(1) médio |
| Bloom filter | baixa | não | não | O(k) |
| Lista ordenada + busca binária | média | não | sim | O(log N) |

O `set` foi proibido pelo enunciado e consumiria memória demais. A lista ordenada exigiria manter todos os identificadores ou uma cópia compacta, e a busca binária em disco seria mais lenta que o filtro. O Bloom filter é a escolha adequada para a camada preliminar.

## 5. Resultados experimentais

### 5.1 Metodologia

Os dados foram gerados pelo script `gerar_dados.py`:

- **histórico:** 2.000.000 de identificadores únicos, `USR-00000000` a `USR-001E847F`;
- **consultas:** 500.000 identificadores, 250.000 conhecidos (sorteados do histórico) e 250.000 desconhecidos (faixa disjunta a partir de `USR-002DC6C0`);
- **gabarito:** 500.000 linhas com `1` para conhecido e `0` para desconhecido, usadas apenas para medir a taxa observada.

Cada configuração foi executada em processo separado, com o banco SQLite recriado do zero. Os tempos foram medidos com `time.perf_counter()`:

- **carga:** leitura do histórico, inserção no filtro e inserção no SQLite;
- **consultas:** leitura das 500.000 consultas, classificação no filtro, verificação definitiva quando necessário e escrita do arquivo de saída.

A memória da estrutura é medida com `sys.getsizeof(filtro.bits)`, que contabiliza o vetor de bits e o cabeçalho do `bytearray`.

### 5.2 Tabela comparativa

<!-- RESULTADOS_TABELA -->

### 5.3 Análise

<!-- RESULTADOS_ANALISE -->

## 6. Discussão técnica

### 6.1 Vantagens

- **Memória compacta:** o filtro de 0,1% ocupa cerca de 3,43 MiB para 2.000.000 de identificadores.
- **Consulta rápida:** `k` acessos a bits e `k` hashes por consulta, com `k` entre 4 e 10.
- **Zero falso negativo:** a garantia é estrutural, não depende de sorte ou de ajuste.
- **Streaming:** o histórico e as consultas não precisam ser carregados integralmente.
- **Integração simples:** o SQLite fornece a confirmação definitiva sem manter tudo na memória.

### 6.2 Limitações

- **Falsos positivos existem:** a taxa é controlada por `p`, mas nunca é zero. O sistema precisa conviver com verificações desnecessárias.
- **Não suporta remoção:** apagar bits poderia criar falsos negativos. O enunciado considera que não há remoções, mas um sistema real precisaria de uma variante (counting Bloom filter) ou de reconstrução periódica.
- **Depende de `n`:** se o histórico crescer muito além do `n` configurado, a taxa de falsos positivos sobe. É preciso redimensionar ou reconstruir.
- **Não prova presença:** o filtro só prova ausência. A confirmação exige a base definitiva.
- **Qualidade dos hashes:** hashes ruins ou correlacionados aumentam a taxa de falsos positivos. SHA-256 e double hashing reduzem esse risco.
- **Custo de reconstrução:** o filtro é construído em memória a cada execução; não há persistência. Em produção, seria possível salvar o vetor de bits em disco e carregá-lo.

### 6.3 Quando a solução é adequada

O Bloom filter é adequado quando:

- a maior parte das consultas é de itens ausentes;
- a base definitiva é cara e fica em disco ou em outro serviço;
- a memória é limitada;
- tolera-se uma taxa pequena de falsos positivos;
- não há remoção de itens.

É o caso de blocklists de credenciais, cache de consultas, pré-filtro de bancos de dados e detecção de URLs maliciosas. Não é adequado quando a resposta precisa ser exata sem nenhuma consulta adicional, quando há remoções frequentes ou quando o conjunto é pequeno o suficiente para caber em um `set`.

## 7. Como executar

```bash
cd q1
python3 gerar_dados.py
python3 q1.py config_5.txt
python3 q1.py config_1.txt
python3 q1.py config_01.txt
```

Ou:

```bash
cd q1
bash rodar.sh
```

O programa imprime o resumo das métricas e grava a classificação de cada consulta em `dados/saida_*.txt`.

## Apêndice A — Código do Bloom filter

```python
<!-- CODIGO_BLOOM -->
```

## Apêndice B — Trechos do programa principal

```python
<!-- CODIGO_Q1 -->
```

## Apêndice C — Evidências de execução

<!-- EVIDENCIAS -->
