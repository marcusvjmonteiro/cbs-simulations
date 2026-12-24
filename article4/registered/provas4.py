"""Definicao 10: relacao = razao s != 0 (igual 1, oposto -1, mais que k>1, menos que 1/k). Prova por Z3, com enunciados falsos como controle."""
from z3 import *
def prova(n,h,t,esp='PROVADO'):
    s=Solver();s.set('timeout',30000);s.add(*h,Not(t));r={'unsat':'PROVADO','sat':'REFUTADO'}.get(str(s.check()),'INDECISO');print('ok  ' if r==esp else 'ERRO',r,'|',n)
s1,s2,s3,v,H,H2,g,b,e,l,d1=Reals('s1 s2 s3 v H H2 g b e l d1');nz=[s1!=0,s2!=0,s3!=0]
prova('mutua: 1/s desfaz a relacao',nz,(1/s1)*(s1*v)==v)
prova('mutua: a inversa de "mais que" e "menos que"',[s1>1],And(1/s1<1,1/s1>0))
prova('combinatoria: compor e outra relacao da familia',nz,And(s2*(s1*v)==(s1*s2)*v,s1*s2!=0))
prova('oposto do oposto = igual',[s1==-1,s2==-1],s1*s2==1)
prova('A>B e B>C => A>C',[s1>1,s2>1],s1*s2>1)
prova('A>B e C>B nao decidem A>C',[s1>1,s2>1],s1/s2>1,'REFUTADO')
prova('... nem A<C',[s1>1,s2>1],s1/s2<1,'REFUTADO')
prova('"mais que" mantem o sinal e aumenta o tamanho (apetitivo e aversivo)',[s1>1,v!=0],And((s1*v)*v>0,(s1*v)*(s1*v)>v*v))
prova('sem funcao em A nao surge funcao em B',nz+[v==0],s1*v==0)
prova('CONTROLE forma aditiva: "mais que" aumenta o tamanho do aversivo',[d1>0,v<0],(v+d1)*(v+d1)>v*v,'REFUTADO')
prova('selecao cruzada pela rede = g*s*(H-H2)',nz,(b+g*s1*H)-(b+g*s1*H2)==g*s1*(H-H2))
prova('consequencia em todo acerto: w e eps inseparaveis',[],l+(v+e)==l+((v+d1)+(e-d1)))
