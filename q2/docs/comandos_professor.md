# Q2 — dados do professor

Comandos para rodar um caso por vez. As saídas ficam em `dados/professor/minha_saida/`.

## 01_basico_agm_unica

Rede simples com uma única árvore geradora mínima.

```bash
cd q2
mkdir -p dados/professor/minha_saida/01_basico_agm_unica

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/01_basico_agm_unica/rede.txt > dados/professor/minha_saida/01_basico_agm_unica/saida.txt
mv historico.txt dados/professor/minha_saida/01_basico_agm_unica/historico.txt
```

## 02_paralelas_lacos_duplicadas

Arestas paralelas, laços e conexões duplicadas.

```bash
cd q2
mkdir -p dados/professor/minha_saida/02_paralelas_lacos_duplicadas

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/02_paralelas_lacos_duplicadas/rede.txt > dados/professor/minha_saida/02_paralelas_lacos_duplicadas/saida.txt
mv historico.txt dados/professor/minha_saida/02_paralelas_lacos_duplicadas/historico.txt
```

## 03_multiplas_agms_empate

Vários empates de custo (múltiplas AGMs possíveis).

```bash
cd q2
mkdir -p dados/professor/minha_saida/03_multiplas_agms_empate

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/03_multiplas_agms_empate/rede.txt > dados/professor/minha_saida/03_multiplas_agms_empate/saida.txt
mv historico.txt dados/professor/minha_saida/03_multiplas_agms_empate/historico.txt
```

## 04_desconectada_com_isolado

Rede desconectada com um município isolado.

```bash
cd q2
mkdir -p dados/professor/minha_saida/04_desconectada_com_isolado

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/04_desconectada_com_isolado/rede.txt > dados/professor/minha_saida/04_desconectada_com_isolado/saida.txt
mv historico.txt dados/professor/minha_saida/04_desconectada_com_isolado/historico.txt
```

## 05_um_municipio_sem_conexoes

Só 1 município e nenhuma conexão.

```bash
cd q2
mkdir -p dados/professor/minha_saida/05_um_municipio_sem_conexoes

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/05_um_municipio_sem_conexoes/rede.txt > dados/professor/minha_saida/05_um_municipio_sem_conexoes/saida.txt
mv historico.txt dados/professor/minha_saida/05_um_municipio_sem_conexoes/historico.txt
```

## 06_ciclo_barato_nao_pode_enganar

Ciclo barato que não pode entrar na AGM.

```bash
cd q2
mkdir -p dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/fixos/06_ciclo_barato_nao_pode_enganar/rede.txt > dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar/saida.txt
mv historico.txt dados/professor/minha_saida/06_ciclo_barato_nao_pode_enganar/historico.txt
```

## grande_10k_50k

10.000 municípios e 50.000 conexões.

```bash
cd q2
mkdir -p dados/professor/minha_saida/grande_10k_50k

PYTHONUTF8=1 py src/q2.py exemplos/professor/q2_conecta/grandes/grande_10k_50k/rede.txt > dados/professor/minha_saida/grande_10k_50k/saida.txt
mv historico.txt dados/professor/minha_saida/grande_10k_50k/historico.txt
```
