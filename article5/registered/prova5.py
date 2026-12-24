"""Definicao 13. I e S em log-chance; provas em Z3 com controles falsos."""
from z3 import *
def prova(n,h,t,esp='PROVADO'):
    s=Solver();s.set('timeout',30000);s.add(*h,Not(t));r={'unsat':'PROVADO','sat':'REFUTADO'}.get(str(s.check()),'INDECISO');print('ok  ' if r==esp else 'ERRO',r,'|',n)
b,d,v,w,H,H2,f,a,D,E,X,Y,A,k=Reals('b d v w H H2 f a D E X Y A k')
I=lambda f,D,a,E,A:f*(1-D)+a*(1-E)+A
prova('sofrimento que desloca tudo por igual nao muda I',[],((b-k+H)-(b-k+H-X))==((b+H)-(b+H-X)))
prova('nem S',[],((b-k+H)-(b-k+H2))==((b+H)-(b+H2)))
prova('CONTROLE: em chance (razao simples) o mesmo nao vale',[X>0,Y>0,X<1,Y<1,k>0,k<1],X/(1+X)-Y/(1+Y)==k*X/(1+k*X)-k*Y/(1+k*Y),'REFUTADO')
prova('desfusao maior nunca aumenta I',[f>=0,D<=X],I(f,X,a,E,A)<=I(f,D,a,E,A))
prova('desfusao e eu-como-contexto sao trocaveis: toda queda de I por um pode vir do outro',[f>0,a>0,D>=0,D<=1,f*D<=a],Exists([X],And(X>=0,X<=1,I(f,D,a,0,A)==I(f,0,a,X,A))))
prova('I=0 com fusao e esquiva presentes exige ambas anuladas',[f>0,a>0,A>=0,D>=0,D<=1,E>=0,E<=1,I(f,D,a,E,A)==0],And(D==1,E==1,A==0))
prova('CONTROLE: I=0 garante S>0',[I(f,D,a,E,A)==0],H-H2>0,'REFUTADO')
