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

```text
consulta
   |
   v
Bloom filter
   |
   +-- algum bit 0 --> DEFINITIVAMENTE_DESCONHECIDO (sem SQLite)
   |
   +-- todos os bits 1 --> POSSIVELMENTE_CONHECIDO --> SQLite
                                                       |
                                                       +-- achou --> ENCONTRADO
                                                       +-- nao achou --> NAO_ENCONTRADO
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

A tabela é criada com `id TEXT PRIMARY KEY`, o que cria o índice B-tree usado nas consultas.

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

### 5.3 Análise

O ambiente de execução foi:

| Item | Valor |
|---|---|
| Sistema | WSL2 — Ubuntu (kernel 6.18.33.1) |
| Python | 3.14.4 |
| CPU | AMD Ryzen 5 7430U, 12 vCPUs |
| Memória | 7,5 GB |
| Filesystem dos dados | ext4 nativo do WSL2 |

Os tempos foram medidos com os dados, o banco e a saída no filesystem nativo do WSL2 (ext4). A pasta do projeto no Windows fica em `/mnt/c`, que adiciona uma camada de tradução de I/O; por isso os tempos absolutos podem ser maiores se o programa for executado diretamente nela. A classificação e as contagens não mudam. A conexão usa o comportamento padrão do SQLite; o índice vem do `id TEXT PRIMARY KEY`.

**Memória.** O crescimento acompanha o previsto: 1,487 MB com 5%, 2,285 MB com 1% e 3,428 MB com 0,1%. A configuração de 0,1% usa cerca de 2,3 vezes mais memória que a de 5%, porque precisa de 14,38 bits por identificador em vez de 6,24. Mesmo assim, são apenas 3,428 MB para 2.000.000 de identificadores — muito menos que um `set` com todas as strings.

**Carga.** O tempo de carga cresceu de 25,514 s para 33,378 s. A diferença vem do maior número de bits e de hashes por identificador (k passou de 4 para 10). A inserção no SQLite é a mesma nas três configurações e representa boa parte do tempo; o journal padrão e a sincronização com o disco deixam essa etapa mais cara. É por isso que o crescimento não é proporcional ao número de hashes.

**Consultas.** Os tempos foram 19,206 s, 18,336 s e 18,719 s. A configuração de 1% foi a mais rápida porque faz menos verificações definitivas que a de 5% (252.527 contra 262.629) e usa menos hashes que a de 0,1% (7 contra 10). A de 0,1% faz apenas 250.235 verificações definitivas, mas cada consulta percorre 10 posições; o custo extra do filtro compensa parte da economia no SQLite. O SQLite usa o cache padrão, então cada verificação definitiva faz I/O; por isso o tempo é dominado pelo banco e pela leitura das 500.000 linhas, não pelo número de hashes.

**Qualidade das classificações.** As consultas dispensadas subiram de 237.371 para 249.765, e as verificações definitivas caíram de 262.629 para 250.235. Isso mostra o efeito direto do FPR: com 5%, 12.629 desconhecidos foram encaminhados sem necessidade; com 0,1%, apenas 235. As taxas observadas foram 5,0516%, 1,0108% e 0,0940%, próximas das taxas teóricas com `k` arredondado (5,0269%, 1,0039% e 0,100002%). A diferença é compatível com a variabilidade amostral de 250.000 consultas desconhecidas.

**Falsos negativos.** Em todas as configurações, os falsos negativos foram **0**. Nenhum identificador do histórico foi classificado como `DEFINITIVAMENTE_DESCONHECIDO`, o que confirma a garantia do Bloom filter. Os erros definitivos também foram 0: toda consulta conhecida que chegou ao SQLite foi encontrada, e nenhuma consulta desconhecida foi encontrada por engano.

**Leitura geral.** O experimento confirma o trade-off esperado: menos falsos positivos custam mais memória e mais hashes, mas reduzem a carga na base definitiva. Para a Sentinela, a configuração de 1% parece o melhor equilíbrio: usa 2,285 MB, dispensa 247.473 consultas (49,5% do total) e deixa apenas 2.527 alarmes falsos. A de 0,1% reduz os alarmes para 235, mas usa 50% mais memória e um hash a mais por consulta; a de 5% economiza memória, mas manda 12.629 desconhecidos para a base sem necessidade.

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

O programa imprime o resumo das métricas e grava a classificação de cada consulta em `dados/saida_*.txt`.

## Apêndice A — Código do Bloom filter

```python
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
            if not (self.bits[pos // 8] & (1 << (pos % 8))):
                return False
        return True
```

## Apêndice B — Trechos do programa principal

```python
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

# ...

if not filtro.pode_existir(item):
    # O filtro garante que o item nao esta no historico
    classificacao = "DEFINITIVAMENTE_DESCONHECIDO"
    verificacao = "DISPENSADA"
    dispensadas += 1
else:
    # Pode ser um ID do historico ou um alarme falso
    classificacao = "POSSIVELMENTE_CONHECIDO"
    definitivas += 1
    achou = banco.execute(
        "SELECT 1 FROM historico WHERE id = ? LIMIT 1", (item,)
    ).fetchone()
    if achou:
        verificacao = "ENCONTRADO"
    else:
        verificacao = "NÃO_ENCONTRADO"
        if not eh_conhecida:
            alarmes_falsos += 1
```

## Apêndice C — Evidências de execução

### C.1 Resumo da configuração de 5%

```text
=== QUESTAO 1 - BLOOM FILTER ===
Configuracao: config_5.txt
n esperado: 2000000
p desejado: 0.05
m (bits): 12470448
k (hashes): 4
p teorico: 0.050269
IDs carregados: 2000000
Memoria da estrutura (MB): 1.487
Tempo de carga (s): 25.514
Tempo de consultas (s): 19.206
Consultas processadas: 500000
Consultas dispensadas: 237371
Verificacoes definitivas: 262629
Alarmes falsos: 12629
Consultas conhecidas: 250000
Consultas desconhecidas: 250000
Falsos negativos: 0
Erros definitivos: 0
Taxa observada de FPR: 0.050516
Taxa observada de FPR (%): 5.0516
```

### C.2 Resumo da configuração de 1%

```text
=== QUESTAO 1 - BLOOM FILTER ===
Configuracao: config_1.txt
n esperado: 2000000
p desejado: 0.01
m (bits): 19170116
k (hashes): 7
p teorico: 0.010039
IDs carregados: 2000000
Memoria da estrutura (MB): 2.285
Tempo de carga (s): 31.879
Tempo de consultas (s): 18.336
Consultas processadas: 500000
Consultas dispensadas: 247473
Verificacoes definitivas: 252527
Alarmes falsos: 2527
Consultas conhecidas: 250000
Consultas desconhecidas: 250000
Falsos negativos: 0
Erros definitivos: 0
Taxa observada de FPR: 0.010108
Taxa observada de FPR (%): 1.0108
```

### C.3 Resumo da configuração de 0,1%

```text
=== QUESTAO 1 - BLOOM FILTER ===
Configuracao: config_01.txt
n esperado: 2000000
p desejado: 0.001
m (bits): 28755175
k (hashes): 10
p teorico: 0.001
IDs carregados: 2000000
Memoria da estrutura (MB): 3.428
Tempo de carga (s): 33.378
Tempo de consultas (s): 18.719
Consultas processadas: 500000
Consultas dispensadas: 249765
Verificacoes definitivas: 250235
Alarmes falsos: 235
Consultas conhecidas: 250000
Consultas desconhecidas: 250000
Falsos negativos: 0
Erros definitivos: 0
Taxa observada de FPR: 0.00094
Taxa observada de FPR (%): 0.094
```

### C.4 Amostra da saída de 5%

```text
USR-0014762F
Classificação: POSSIVELMENTE_CONHECIDO
Verificação definitiva: ENCONTRADO

USR-002DC6C0
Classificação: DEFINITIVAMENTE_DESCONHECIDO
Verificação definitiva: DISPENSADA

USR-002DC6D7
Classificação: POSSIVELMENTE_CONHECIDO
Verificação definitiva: NÃO_ENCONTRADO
```

O primeiro bloco é uma consulta conhecida: o filtro respondeu `POSSIVELMENTE_CONHECIDO` e o SQLite confirmou `ENCONTRADO`. O segundo é um desconhecido que o filtro descartou com segurança. O terceiro é um **alarme falso**: o filtro respondeu `POSSIVELMENTE_CONHECIDO`, mas o SQLite não encontrou o identificador. É exatamente o comportamento permitido pelo enunciado.

### C.5 Comandos executados

```text
python3 src/gerar_dados.py
python3 src/q1.py config_5.txt
python3 src/q1.py config_1.txt
python3 src/q1.py config_01.txt
```

As saídas completas ficam em `dados/saida_5.txt`, `dados/saida_1.txt` e `dados/saida_01.txt`; os resumos de cada execução são impressos no console e gravados em `dados/resumo_5.txt`, `dados/resumo_1.txt` e `dados/resumo_01.txt` pelo `scripts/rodar.sh`.
