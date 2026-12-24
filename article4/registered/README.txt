Artigo 4: gcc -O3 -ffast-math -shared -fPIC l4.c -o l4.so -lm
  python3 estudo4.py rede 60 200 10000 1000000 W ; python3 estudo4.py regra 60 200 10000 1000000 W
  desenhos secundarios, para rede e regra: 30 200 1000 1000000 W ; 60 100 1000 1000000 W
  python3 analise.py 4rede res4_rede_60x200_s1000000.csv ; python3 analise.py 4regra res4_regra_60x200_s1000000.csv
  provas (pip install z3-solver): python3 provas4.py

