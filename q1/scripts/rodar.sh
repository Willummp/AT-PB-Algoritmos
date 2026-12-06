#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

python3 src/gerar_dados.py
python3 src/q1.py config_5.txt | tee dados/resumo_5.txt
python3 src/q1.py config_1.txt | tee dados/resumo_1.txt
python3 src/q1.py config_01.txt | tee dados/resumo_01.txt
