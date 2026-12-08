#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

python3 src/gerar_redes.py

python3 src/q2.py exemplos/rede_exemplo.txt > evidencias/saida_exemplo.txt
cp historico.txt evidencias/historico_exemplo.txt

python3 src/q2.py dados/rede_desconectada.txt > evidencias/saida_desconectada.txt
cp historico.txt evidencias/historico_desconectada.txt

python3 src/benchmark.py dados/rede_A.txt | tee evidencias/bench_A.txt
python3 src/benchmark.py dados/rede_B.txt | tee evidencias/bench_B.txt
python3 src/benchmark.py dados/rede_C.txt | tee evidencias/bench_C.txt

python3 src/benchmark.py --union-find | tee evidencias/bench_union_find.txt

python3 -m unittest discover -s tests -v 2>&1 | tee evidencias/testes.txt
