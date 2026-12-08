# Relatório Técnico — Questão 2

## Operação Conecta Brasil: MST com Kruskal e Union-Find

**Aluno:** Lucas Ferreira  
**Disciplina:** Projeto de Bloco — Algoritmos e Estruturas de Dados  
**Data:** Dezembro de 2026

---

## 1. O problema

A Conecta Brasil precisa interligar todos os municípios de uma região usando fibra óptica pelo menor custo total. Cada conexão possível tem um custo e pode ser construída ou não. O objetivo é escolher um subconjunto de conexões que deixe todos os municípios conectados, direta ou indiretamente, sem ciclos desnecessários e com custo mínimo.

Se não existir um conjunto de conexões capaz de conectar todos os municípios, o sistema deve informar que o projeto é inviável e identificar os grupos que ficariam isolados. O sistema também deve registrar a evolução da rede e permitir consultar se dois municípios estão conectados.

## 2. Modelagem do problema

O problema é um **grafo não direcionado, ponderado e conexo** (quando viável):

- cada **município** é um vértice, numerado de `1` a `N`;
- cada **conexão possível** é uma aresta `(A, B)` com peso `C`;
- o peso é o custo de implantação;
- o objetivo é encontrar uma **árvore geradora de custo mínimo** (MST).

Uma árvore geradora com `N` vértices tem exatamente `N - 1` arestas. Se o grafo tiver mais de uma componente conexa, não existe árvore geradora e o projeto é inviável.

A representação computacional é uma **lista de arestas** `(custo, a, b)`, porque Kruskal precisa ordenar as arestas por custo e não precisa da matriz de adjacência. Isso também economiza memória para redes com 50.000 municípios e 250.000 conexões.

## 3. Estratégia de seleção

### 3.1 Kruskal

O algoritmo de Kruskal funciona assim:

1. Ordena todas as arestas por custo crescente.
2. Percorre as arestas nessa ordem.
3. Para cada aresta `(a, b)`, verifica se `a` e `b` já estão no mesmo grupo conectado.
4. Se estiverem, a aresta formaria um ciclo e é descartada.
5. Se não estiverem, a aresta é selecionada e os dois grupos são unidos.
6. Para quando o número de grupos chega a 1 (ou quando as arestas acabam).

No exemplo do enunciado, as arestas selecionadas são `6-7` (3), `5-6` (4), `1-3` (5), `4-5` (6), `3-4` (7) e `1-2` (8), com custo total 33.

<div class="figure">
<img src="figuras/grafo_exemplo.png" alt="Grafo do exemplo com a MST destacada">
</div>
<div class="caption">Figura 1 — Exemplo do enunciado. Em azul, as 6 conexões da MST (custo total 33); em cinza tracejado, as 5 descartadas.</div>

### 3.2 Por que o algoritmo é guloso e mesmo assim ótimo

A intuição de “pegar sempre a aresta mais barata que não forma ciclo” parece arriscada, mas é correta. A prova usa a **propriedade do corte**:

- Um **corte** é uma divisão dos vértices em dois conjuntos, `S` e `V - S`.
- A aresta de menor custo que cruza o corte pertence a alguma MST.
- Quando Kruskal considera uma aresta `e = (u, v)` que conecta dois grupos diferentes, `e` é a aresta mais barata que cruza o corte formado pelo grupo de `u` e o resto do grafo, entre as arestas ainda não processadas.
- Pela propriedade do corte, existe uma MST que contém `e`.

A prova por troca é direta: suponha que o conjunto `T` escolhido até agora está contido em alguma MST `T*`. Se `e` já está em `T*`, nada a fazer. Se não está, adicionar `e` a `T*` cria um ciclo. Esse ciclo tem outra aresta `f` que cruza o mesmo corte. Como `e` é a mais barata que cruza o corte, `w(f) >= w(e)`. Trocando `f` por `e`, o custo não aumenta e a nova árvore continua sendo uma MST, agora contendo `T` mais `e`. Por indução, o conjunto final é uma MST.

Quando Kruskal descarta uma aresta que formaria ciclo, ela é a aresta mais pesada do ciclo (porque as arestas são processadas em ordem crescente). Pela **propriedade do ciclo**, ela não precisa fazer parte de nenhuma MST que contenha as arestas já escolhidas. O descarte é seguro.

### 3.3 Empates e unicidade

Se duas arestas têm o mesmo custo, pode existir mais de uma MST. O algoritmo escolhe uma delas, ordenando também por `a` e `b` para ter uma saída determinística. O **custo total** é o mesmo em qualquer MST; o conjunto de arestas pode variar. Os testes verificam o custo e a conectividade, não uma lista específica de arestas.

## 4. Gerenciamento da conectividade

### 4.1 Union-Find

A estrutura que controla os grupos é um **Union-Find** (ou Disjoint Set Union), implementado em `src/union_find.py`. Ela mantém:

- `pai[x]`: o pai de `x` na árvore do grupo;
- `tamanho[x]`: quantos elementos o grupo de `x` tem (usado na união por tamanho);
- `grupos`: quantos grupos independentes existem no momento.

Cada município começa como seu próprio grupo:

```python
self.pai = list(range(n + 1))
self.tamanho = [1] * (n + 1)
self.grupos = n
```

### 4.2 Encontrar a raiz

`encontrar(x)` sobe pela árvore até a raiz e, na volta, aponta todos os nós diretamente para a raiz. É a **compressão de caminho**:

```python
def encontrar(self, x):
    if self.pai[x] != x:
        self.pai[x] = self.encontrar(self.pai[x])
    return self.pai[x]
```

### 4.3 Unir dois grupos

`unir(a, b)` encontra as duas raízes. Se forem iguais, os municípios já estão conectados e a aresta formaria ciclo; retorna `False`. Caso contrário, o grupo menor entra no maior:

```python
def unir(self, a, b):
    raiz_a = self.encontrar(a)
    raiz_b = self.encontrar(b)
    if raiz_a == raiz_b:
        return False
    if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
        raiz_a, raiz_b = raiz_b, raiz_a
    self.pai[raiz_b] = raiz_a
    self.tamanho[raiz_a] += self.tamanho[raiz_b]
    self.grupos -= 1
    return True
```

O contador `grupos` é decrementado dentro de `unir` a cada união bem-sucedida.

As operações são independentes: `encontrar` responde “a qual grupo pertence?” e `unir` consolida dois grupos. É exatamente o que o enunciado pede no RF04.

### 4.4 Histórico e consulta de conectividade

Cada vez que uma aresta é selecionada, o programa grava no `historico.txt`:

```text
Conexão: 6 - 7
Custo: 3
Grupos independentes restantes: 6
```

O número de grupos restantes é `N - quantidade de arestas selecionadas`. No fim, se `grupos == 1`, a rede está completa. A consulta de conectividade é `uf.encontrar(a) == uf.encontrar(b)`, disponível pela linha de comando:

```bash
python3 src/q2.py exemplos/rede_exemplo.txt 1 7
```

## 5. Otimizações implementadas

### 5.1 Path compression

Sem compressão, uma sequência de uniões pode criar uma árvore profunda. A compressão faz cada consulta “achatar” o caminho, apontando os nós diretamente para a raiz. O custo amortizado das consultas cai muito.

### 5.2 Union by size

Na união, a árvore menor é pendurada na maior. Isso limita a altura da árvore a `O(log N)` mesmo sem compressão. Com as duas otimizações juntas, o custo amortizado é `O(α(N))`, onde `α` é a inversa da função de Ackermann e vale menos que 5 para qualquer `N` prático.

### 5.3 Efeito medido

O script `src/benchmark.py --union-find` cria uma cadeia de 10.000 nós (o pior caso para a união ingênua) e compara as duas versões:

| Versão | Tempo |
|---|---:|
| Sem otimização | 1,360390 s |
| Com path compression + union by size | 0,010873 s |
| Ganho | 125,11× |

O ganho é grande porque, sem as otimizações, cada `encontrar` percorre uma cadeia longa; com elas, a árvore fica rasa e as consultas seguintes são quase constantes.

## 6. Análise de complexidade

### 6.1 Tempo

- **Leitura:** `O(M)`.
- **Ordenação:** `O(M log M)`, o termo dominante.
- **Kruskal:** cada aresta passa por `unir`, que é `O(α(N))` amortizado. No total, `O(M α(N))`.
- **Total:** `O(M log M)`.

### 6.2 Espaço

- Lista de arestas: `O(M)`.
- Union-Find: dois vetores de tamanho `N + 1`, portanto `O(N)`.
- Total: `O(N + M)`.

Para o cenário C (50.000 municípios e 250.000 conexões), a memória medida foi de 46,489 MB de pico, incluindo a lista de arestas e a estrutura do Union-Find.

### 6.3 Comparação com alternativas

| Algoritmo | Complexidade | Observação |
|---|---|---|
| Kruskal | `O(M log M)` | melhor para lista de arestas esparsa |
| Prim com heap | `O(M log N)` | melhor para grafo denso com adjacência |
| Prim com matriz | `O(N²)` | simples, mas caro para 50.000 vértices |

Kruskal foi escolhido porque a entrada já é uma lista de arestas e o grafo é esparso (`M` próximo de `5N` nos cenários). A ordenação é o único passo caro, e ela é feita uma vez.

## 7. Resultados experimentais

### 7.1 Metodologia

Os cenários foram gerados por `src/gerar_redes.py`, com uma árvore geradora aleatória para garantir conectividade e arestas extras até o total `M`. Os tempos e a memória foram medidos por `src/benchmark.py`:

- **tempo:** leitura do arquivo + ordenação + Kruskal, com `time.perf_counter()`;
- **memória:** pico de alocação com `tracemalloc`;
- **selecionadas:** arestas da MST;
- **descartadas:** `M - selecionadas`.

O ambiente foi o mesmo da Q1: WSL2, Python 3.14.4, AMD Ryzen 5 7430U, 12 vCPUs, 7,5 GB de RAM, dados no filesystem nativo do WSL2 (ext4).

### 7.2 Tabela comparativa

| Cenário | N | M | Tempo (s) | Memória pico (MB) | Selecionadas | Custo final | Descartadas |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Pequena | 100 | 500 | 0,002398 | 0,181 | 99 | 10.003 | 401 |
| B — Regional | 5.000 | 25.000 | 0,147150 | 4,576 | 4.999 | 598.121 | 20.001 |
| C — Nacional | 50.000 | 250.000 | 1,870942 | 46,489 | 49.999 | 6.038.721 | 200.001 |

### 7.3 Análise

O crescimento é compatível com `O(M log M)`: de A para C, `M` cresce 500 vezes e o tempo cresce cerca de 780 vezes. A memória cresce de forma aproximadamente linear com `M`: 0,181 MB, 4,576 MB e 46,489 MB. O cenário C processa 250.000 conexões em menos de 2 segundos.

Em todos os cenários conectados, o número de arestas selecionadas foi exatamente `N - 1`, como esperado para uma árvore geradora. As conexões descartadas foram `M - (N - 1)`: 401, 20.001 e 200.001. O custo final é o custo da MST; não é o menor custo possível para cada conexão individual, mas o menor custo total para conectar todos os municípios.

### 7.4 Rede desconectada

O arquivo `dados/rede_desconectada.txt` tem 10 municípios divididos em dois grupos: `1-5` e `6-10`, sem nenhuma conexão entre eles. O programa seleciona as 8 conexões internas, mas termina com 2 grupos:

```text
Situação: PROJETO INVIÁVEL
Grupos isolados:
Grupo 1 : 1 2 3 4 5
Grupo 2 : 6 7 8 9 10
```

Isso mostra que o algoritmo não inventa conectividade: ele constrói a floresta mínima e reporta exatamente as componentes que ficaram separadas.

<div class="figure">
<img src="figuras/grafo_desconectado.png" alt="Rede desconectada com dois grupos isolados">
</div>
<div class="caption">Figura 2 — Rede desconectada: as conexões internas de 1–5 e 6–10 são selecionadas, mas não existe ligação entre os grupos.</div>

## 8. Limitações

O MST minimiza o custo total, mas não resolve todos os problemas de uma rede real:

- **Redundância:** uma árvore tem caminho único entre cada par de municípios. A queda de uma conexão pode isolar uma região inteira. Redes reais costumam exigir rotas alternativas, o que é um problema diferente (e mais caro).
- **Latência e capacidade:** o custo de implantação não mede atraso, perda ou largura de banda. Um caminho mais barato pode ser pior para o tráfego.
- **Custos dinâmicos:** preços, licenças e condições de terreno mudam; o MST é estático e precisa ser recalculado.
- **Empates:** quando há muitos custos iguais, existe mais de uma MST. O programa escolhe uma, mas o custo total é o mesmo.
- **Dados incompletos:** se faltar uma conexão viável no arquivo, o programa corretamente declara inviabilidade, mas não sugere onde construir a conexão que falta.
- **Escala:** para milhões de arestas, a lista de arestas em memória pode ser o gargalo; seria necessário processar em blocos ou usar uma representação mais compacta.

## 9. Como executar

```bash
cd q2
python3 src/q2.py exemplos/rede_exemplo.txt
python3 src/gerar_redes.py
python3 src/benchmark.py dados/rede_C.txt
python3 src/benchmark.py --union-find
python3 -m unittest discover -s tests -v
```

Ou tudo de uma vez:

```bash
cd q2
bash scripts/rodar.sh
```

## Apêndice A — Código principal

```python
# src/union_find.py
class UnionFind:
    def __init__(self, n):
        self.pai = list(range(n + 1))
        self.tamanho = [1] * (n + 1)
        self.grupos = n

    def encontrar(self, x):
        if self.pai[x] != x:
            self.pai[x] = self.encontrar(self.pai[x])
        return self.pai[x]

    def unir(self, a, b):
        raiz_a = self.encontrar(a)
        raiz_b = self.encontrar(b)
        if raiz_a == raiz_b:
            return False
        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a
        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]
        self.grupos -= 1
        return True


# src/q2.py
def kruskal(n, arestas):
    uf = UnionFind(n)
    selecionadas = []
    for custo, a, b in sorted(arestas):
        if uf.unir(a, b):
            selecionadas.append((a, b, custo, uf.grupos))
    return uf, selecionadas
```

## Apêndice B — Evidências de execução

### B.1 Exemplo do enunciado

```text
=== CONECTA BRASIL ===

Municípios analisados: 7
Conexões disponíveis: 11

Conexões selecionadas:

6 - 7 | Custo: 3
5 - 6 | Custo: 4
1 - 3 | Custo: 5
4 - 5 | Custo: 6
3 - 4 | Custo: 7
1 - 2 | Custo: 8

----------------------------

Total de conexões: 6
Custo total: 33

Custo de todas as conexões: 88
Economia obtida: 55
Economia percentual: 62,50%

Situação: REDE COMPLETAMENTE CONECTADA
```

### B.2 Histórico do exemplo

```text
Conexão: 6 - 7
Custo: 3
Grupos independentes restantes: 6

Conexão: 5 - 6
Custo: 4
Grupos independentes restantes: 5

Conexão: 1 - 3
Custo: 5
Grupos independentes restantes: 4

Conexão: 4 - 5
Custo: 6
Grupos independentes restantes: 3

Conexão: 3 - 4
Custo: 7
Grupos independentes restantes: 2

Conexão: 1 - 2
Custo: 8
Grupos independentes restantes: 1
```

### B.3 Rede desconectada

```text
=== CONECTA BRASIL ===

Municípios analisados: 10
Conexões disponíveis: 8

Conexões selecionadas:

7 - 8 | Custo: 1
4 - 5 | Custo: 2
9 - 10 | Custo: 2
2 - 3 | Custo: 3
1 - 2 | Custo: 4
3 - 4 | Custo: 5
6 - 7 | Custo: 6
8 - 9 | Custo: 7

----------------------------

Total de conexões: 8
Custo total: 30

Custo de todas as conexões: 30

Situação: PROJETO INVIÁVEL
Grupos isolados:
Grupo 1 : 1 2 3 4 5
Grupo 2 : 6 7 8 9 10
```

### B.4 Benchmarks dos cenários

```text
=== BENCHMARK Q2 ===
Arquivo: dados/rede_A.txt
Municipios: 100
Conexoes disponiveis: 500
Tempo total (s): 0.002398
Memoria pico (MB): 0.181
Conexoes selecionadas: 99
Custo final: 10003
Conexoes descartadas: 401
Custo de todas: 242723
Situacao: CONECTADA
Grupos restantes: 1
```

```text
=== BENCHMARK Q2 ===
Arquivo: dados/rede_B.txt
Municipios: 5000
Conexoes disponiveis: 25000
Tempo total (s): 0.14715
Memoria pico (MB): 4.576
Conexoes selecionadas: 4999
Custo final: 598121
Conexoes descartadas: 20001
Custo de todas: 12448516
Situacao: CONECTADA
Grupos restantes: 1
```

```text
=== BENCHMARK Q2 ===
Arquivo: dados/rede_C.txt
Municipios: 50000
Conexoes disponiveis: 250000
Tempo total (s): 1.870942
Memoria pico (MB): 46.489
Conexoes selecionadas: 49999
Custo final: 6038721
Conexoes descartadas: 200001
Custo de todas: 125062677
Situacao: CONECTADA
Grupos restantes: 1
```

### B.5 Comparação do Union-Find

```text
=== BENCHMARK UNION-FIND ===
Nos: 10000
Sem otimizacao (s): 1.36039
Com path compression + union by size (s): 0.010873
Ganho (x): 125.11
```

### B.6 Testes automatizados

```text
test_consulta_de_conectividade (test_q2.TestKruskal.test_consulta_de_conectividade) ... ok
test_custos_iguais (test_q2.TestKruskal.test_custos_iguais) ... ok
test_duplicadas_e_laco (test_q2.TestKruskal.test_duplicadas_e_laco) ... ok
test_exemplo_do_enunciado (test_q2.TestKruskal.test_exemplo_do_enunciado) ... ok
test_rede_desconectada (test_q2.TestKruskal.test_rede_desconectada) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
```

As evidências completas estão em `evidencias/`.
