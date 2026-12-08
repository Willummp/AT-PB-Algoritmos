#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

PYTHON="${PYTHON:-py}"
export PYTHONUTF8=1

# 01_basico_agm_unica
mkdir -p dados/professor/minha_saida/01_basico_agm_unica
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/01_basico_agm_unica/rede.txt > dados/professor/minha_saida/01_basico_agm_unica/saida.txt
mv historico.txt dados/professor/minha_saida/01_basico_agm_unica/historico.txt

# 02_paralelas_lacos_duplicadas
mkdir -p dados/professor/minha_saida/02_paralelas_lacos_duplicadas
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/02_paralelas_lacos_duplicadas/rede.txt > dados/professor/minha_saida/02_paralelas_lacos_duplicadas/saida.txt
mv historico.txt dados/professor/minha_saida/02_paralelas_lacos_duplicadas/historico.txt

# 03_multiplas_agms_empate
mkdir -p dados/professor/minha_saida/03_multiplas_agms_empate
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/03_multiplas_agms_empate/rede.txt > dados/professor/minha_saida/03_multiplas_agms_empate/saida.txt
mv historico.txt dados/professor/minha_saida/03_multiplas_agms_empate/historico.txt

# 04_desconectada_com_isolado
mkdir -p dados/professor/minha_saida/04_desconectada_com_isolado
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/04_desconectada_com_isolado/rede.txt > dados/professor/minha_saida/04_desconectada_com_isolado/saida.txt
mv historico.txt dados/professor/minha_saida/04_desconectada_com_isolado/historico.txt

# 05_um_municipio_sem_conexoes
mkdir -p dados/professor/minha_saida/05_um_municipio_sem_conexoes
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/05_um_municipio_sem_conexoes/rede.txt > dados/professor/minha_saida/05_um_municipio_sem_conexoes/saida.txt
mv historico.txt dados/professor/minha_saida/05_um_municipio_sem_conexoes/historico.txt

# 06_ciclo_barato_nao_pode_enganar
mkdir -p dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/fixos/06_ciclo_barato_nao_pode_enganar/rede.txt > dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar/saida.txt
mv historico.txt dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar/historico.txt

# grande_10k_50k
mkdir -p dados/professor/minha_saida/grande_10k_50k
"$PYTHON" src/q2.py exemplos/professor/q2_conecta/grandes/grande_10k_50k/rede.txt > dados/professor/minha_saida/grande_10k_50k/saida.txt
mv historico.txt dados/professor/minha_saida/grande_10k_50k/historico.txt
