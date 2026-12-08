#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

PYTHON="${PYTHON:-py}"
export PYTHONUTF8=1

mkdir -p build dados/professor/minha_saida

# 01_basico
cat > build/01_basico.txt <<'EOF'
n=5
p=0.05
historico=dados/professor/q1_sentinela/fixos/01_basico/historico.txt
consultas=dados/professor/q1_sentinela/fixos/01_basico/consultas.txt
banco=dados/professor/minha_saida/01_basico.db
saida=dados/professor/minha_saida/01_basico.txt
EOF
"$PYTHON" src/q1.py build/01_basico.txt | tee dados/professor/minha_saida/01_basico_resumo.txt

# 02_todas_conhecidas_divisao_zero
cat > build/02_todas_conhecidas_divisao_zero.txt <<'EOF'
n=3
p=0.05
historico=dados/professor/q1_sentinela/fixos/02_todas_conhecidas_divisao_zero/historico.txt
consultas=dados/professor/q1_sentinela/fixos/02_todas_conhecidas_divisao_zero/consultas.txt
banco=dados/professor/minha_saida/02_todas_conhecidas_divisao_zero.db
saida=dados/professor/minha_saida/02_todas_conhecidas_divisao_zero.txt
EOF
"$PYTHON" src/q1.py build/02_todas_conhecidas_divisao_zero.txt | tee dados/professor/minha_saida/02_todas_conhecidas_divisao_zero_resumo.txt

# 03_todas_desconhecidas
cat > build/03_todas_desconhecidas.txt <<'EOF'
n=3
p=0.05
historico=dados/professor/q1_sentinela/fixos/03_todas_desconhecidas/historico.txt
consultas=dados/professor/q1_sentinela/fixos/03_todas_desconhecidas/consultas.txt
banco=dados/professor/minha_saida/03_todas_desconhecidas.db
saida=dados/professor/minha_saida/03_todas_desconhecidas.txt
EOF
"$PYTHON" src/q1.py build/03_todas_desconhecidas.txt | tee dados/professor/minha_saida/03_todas_desconhecidas_resumo.txt

# 04_pegadinhas_strings
cat > build/04_pegadinhas_strings.txt <<'EOF'
n=6
p=0.05
historico=dados/professor/q1_sentinela/fixos/04_pegadinhas_strings/historico.txt
consultas=dados/professor/q1_sentinela/fixos/04_pegadinhas_strings/consultas.txt
banco=dados/professor/minha_saida/04_pegadinhas_strings.db
saida=dados/professor/minha_saida/04_pegadinhas_strings.txt
EOF
"$PYTHON" src/q1.py build/04_pegadinhas_strings.txt | tee dados/professor/minha_saida/04_pegadinhas_strings_resumo.txt

# grande_200k_100k com p=0.000001
cat > build/grande_200k_100k_5.txt <<'EOF'
n=200000
p=0.000001
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_5.db
saida=dados/professor/minha_saida/grande_200k_100k_5.txt
EOF
"$PYTHON" src/q1.py build/grande_200k_100k_5.txt | tee dados/professor/minha_saida/grande_200k_100k_5_resumo.txt

# grande_200k_100k com p=0.001
cat > build/grande_200k_100k_p01.txt <<'EOF'
n=200000
p=0.001
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_p01.db
saida=dados/professor/minha_saida/grande_200k_100k_p01.txt
EOF
"$PYTHON" src/q1.py build/grande_200k_100k_p01.txt | tee dados/professor/minha_saida/grande_200k_100k_p01_resumo.txt

# grande_200k_100k com p=0.01
cat > build/grande_200k_100k_p1.txt <<'EOF'
n=200000
p=0.01
historico=dados/professor/q1_sentinela/grandes/grande_200k_100k/historico.txt
consultas=dados/professor/q1_sentinela/grandes/grande_200k_100k/consultas.txt
banco=dados/professor/minha_saida/grande_200k_100k_p1.db
saida=dados/professor/minha_saida/grande_200k_100k_p1.txt
EOF
"$PYTHON" src/q1.py build/grande_200k_100k_p1.txt | tee dados/professor/minha_saida/grande_200k_100k_p1_resumo.txt
