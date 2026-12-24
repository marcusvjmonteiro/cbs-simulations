from z3 import *
def prova(n,h,t,esp='PROVADO'):
    s=Solver();s.set('timeout',30000);s.add(*h,Not(t));r={'unsat':'PROVADO','sat':'REFUTADO'}.get(str(s.check()),'INDECISO');print('ok  ' if r==esp else 'ERRO',r,'|',n)
s1,d1,s2,d2,s3,d3,v,H,H2,g,b,e,l=Reals('s1 d1 s2 d2 s3 d3 v H H2 g b e l');sg=[Or(x==1,x==-1) for x in(s1,s2,s3)]
f=lambda s,d,x:s*x+d
prova('mutua: a inversa (s,-s d) desfaz a relacao',sg,f(s1,-s1*d1,f(s1,d1,v))==v)
prova('mutua: a inversa de "mais que" e "menos que"',[s1==1,d1>0],And(-s1*d1<0,s1==1))
prova('combinatoria: compor e outra relacao da mesma familia',sg,And(f(s2,d2,f(s1,d1,v))==f(s1*s2,s2*d1+d2,v),Or(s1*s2==1,s1*s2==-1)))
prova('oposto do oposto = igual',[s1==-1,s2==-1,d1==0,d2==0],f(s2,d2,f(s1,d1,v))==v)
prova('ordem importa (igual/oposto com mais que)',sg,f(s2,d2,f(s1,d1,v))==f(s1,d1,f(s2,d2,v)),'REFUTADO')
prova('A>B e B>C => A>C',[d1>0,d2>0],d1+d2>0)
prova('A>B e C>B: relacao entre A e C nao esta determinada (A>C falha)',[d1>0,d2>0],d1-d2>0,'REFUTADO')
prova('... nem A<C',[d1>0,d2>0],d1-d2<0,'REFUTADO')
prova('selecao cruzada pela rede: efeito = g*s*(H-H2), sem depender de d',sg,(b+g*f(s1,d1,H))-(b+g*f(s1,d1,H2))==g*s1*(H-H2))
prova('consequencia em todo acerto: pratica e selecao do derivar inseparaveis',[],l+(v+e)==l+((v+d1)+(e-d1)))
