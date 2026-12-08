# Q1 — dados do professor

Comandos para rodar um caso por vez. As saídas ficam em `dados/professor/minha_saida/`.

## 01_basico

Consultas mistas, com IDs conhecidos e desconhecidos.

```bash
cd q1
mkdir -p build dados/professor/minha_saida

cat > build/01_basico.txt <<'EOF'
n=5
p=0.05
historico=dados/professor/q1_sentinela/fixos/01_basico/historico.txt
consultas=dados/professor/q1_sentinela/fixos/01_basico/consultas.txt
banco=dados/professor/minha_saida/01_basico.db
saida=dados/professor/minha_saida/01_basico.txt
EOF

PYTHONUTF8=1 py src/q1.py build/01_basico.txt
```

## 02_todas_conhecidas_divisao_zero

Todas as consultas já estão no histórico.

```bash
cd q1

cat > build/02_todas_conhecidas_divisao_zero.txt <<'EOF'
n=3
p=0.05
historico=dados/professor/q1_sentinela/fixos/02_todas_conhecidas_divisao_zero/historico.txt
consultas=dados/professor/q1_sentinela/fixos/02_todas_conhecidas_divisao_zero/consultas.txt
banco=dados/professor/minha_saida/02_todas_conhecidas_divisao_zero.db
saida=dados/professor/minha_saida/02_todas_conhecidas_divisao_zero.txt
EOF

PYTHONUTF8=1 py src/q1.py build/02_todas_conhecidas_divisao_zero.txt
```

## 03_todas_desconhecidas

Todas as consultas são desconhecidas (testa falso positivo).

```bash
cd q1

cat > build/03_todas_desconhecidas.txt <<'EOF'
n=3
p=0.05
historico=dados/professor/q1_sentinela/fixos/03_todas_desconhecidas/historico.txt
consultas=dados/professor/q1_sentinela/fixos/03_todas_desconhecidas/consultas.txt
banco=dados/professor/minha_saida/03_todas_desconhecidas.db
saida=dados/professor/minha_saida/03_todas_desconhecidas.txt
EOF

PYTHONUTF8=1 py src/q1.py build/03_todas_desconhecidas.txt
```

## 04_pegadinhas_strings

IDs parecidos (`USR-1`, `USR-01`, `USR-001`) e uma string muito longa.

```bash
cd q1

cat > build/04_pegadinhas_strings.txt <<'EOF'
n=6
p=0.05
historico=dados/professor/q1_sentinela/fixos/04_pegadinhas_strings/historico.txt
consultas=dados/professor/q1_sentinela/fixos/04_pegadinhas_strings/consultas.txt
banco=dados/professor/minha_saida/04_pegadinhas_strings.db
saida=dados/professor/minha_saida/04_pegadinhas_strings.txt
EOF

PYTHONUTF8=1 py src/q1.py build/04_pegadinhas_strings.txt
```

## grande_200k_100k — p=0.000001

200.000 IDs no histórico e 100.000 consultas, com taxa de falso positivo desejada de 0,0001%.

```bash
cd q1

cat > build/grande_200k_100k_5.txt <<'EOF'
n=200000
p=0.000001
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_5.db
saida=dados/professor/minha_saida/grande_200k_100k_5.txt
EOF

PYTHONUTF8=1 py src/q1.py build/grande_200k_100k_5.txt
```

## grande_200k_100k — p=0.001

Mesmo histórico grande, agora com taxa de falso positivo desejada de 0,1%.

```bash
cd q1

cat > build/grande_200k_100k_p01.txt <<'EOF'
n=200000
p=0.001
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_p01.db
saida=dados/professor/minha_saida/grande_200k_100k_p01.txt
EOF

PYTHONUTF8=1 py src/q1.py build/grande_200k_100k_p01.txt
```

## grande_200k_100k — p=0.01

Mesmo histórico grande, agora com taxa de falso positivo desejada de 1%.

```bash
cd q1

cat > build/grande_200k_100k_p1.txt <<'EOF'
n=200000
p=0.01
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_p1.db
saida=dados/professor/minha_saida/grande_200k_100k_p1.txt
EOF

PYTHONUTF8=1 py src/q1.py build/grande_200k_100k_p1.txt
```
