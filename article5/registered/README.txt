Artigo 5 (pasta artigo5):
  Estudo A: gcc -O3 -ffast-math -shared -fPIC limite.c -o limite.so -lm
  python3 limite.py 20000 1000000 0 ; idem com 1, 2 e 3 no fim   (H1 a H3 nas versoes 0, 1 e 2; H4 na versao 3)
  Estudo B: gcc -O3 -ffast-math -shared -fPIC perfil.c -o perfil.so -lm
  python3 estudo5.py perfil 60 200 10000 1000000 W ; python3 estudo5.py perfil 1 200 1000 1000000 W
  python3 analise.py 5 res5_60x200_s1000000.csv ; provas: python3 prova5.py
