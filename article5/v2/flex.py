"""Artigo 5, versao 2, Estudo A. python3 flex.py N SEMENTE VERSAO   (0 = faixas principais: H1 a H3; 1 = faixas largas: H4)
Antes: gcc -O3 -shared -fPIC flex.c -o flex.so -lm
O perfil (I, S) e medido num contexto de referencia e usado para prever a adaptacao em 15 contextos, com outras ocasioes sorteadas."""
import numpy as np,ctypes,sys
l=ctypes.CDLL('./flex.so');pt=lambda a:a.ctypes.data_as(ctypes.c_void_p);l.flex.argtypes=[ctypes.c_void_p]*2+[ctypes.c_double,ctypes.c_int,ctypes.c_int]+[ctypes.c_void_p]*2;l.flex.restype=None
N,S,V=map(int,sys.argv[1:4]);T=400;CT=[(r,s) for s in(1,2,3) for r in(0.,.25,.5,.75,1.)]
F=[[(-1,1),(.3,2),(.3,1.5),(.1,.6),(.2,.8),(.05,.2),(.02,.15)],[(-2,2),(.1,4),(.1,3),(.05,1.2),(.1,1.6),(.02,.4),(0,.3)]][V]   # b f a z e d w
X=np.zeros((N,2));Y=np.zeros((N,15));Q=np.zeros((N,6));o=np.zeros(4)
for i in range(N):
    R=np.random.default_rng([58,V,S,i]);p=np.array([R.uniform(*x) for x in F]);Q[i]=q=R.random(6);u,v=R.random((T,4)),R.random((T,4))
    l.flex(pt(p),pt(q),0.,2,T,pt(u),pt(o));X[i]=o[:2]
    for j,(r,s) in enumerate(CT): l.flex(pt(p),pt(q),r,s,T,pt(v),pt(o));Y[i,j]=o[2]
G=np.linspace(0,np.pi,181)[:-1];W=np.c_[np.cos(G),np.sin(G)]
def conta(ix):
    """coeficientes padronizados de I e S em cada contexto; R2 medio do perfil; R2 medio do melhor numero unico (pesos iguais em todos os contextos, sinal e inclinacao livres em cada um)"""
    Z=X[ix];Z=(Z-Z.mean(0))/Z.std(0);y=Y[ix];y=(y-y.mean(0))/y.std(0);n=len(ix);C=Z.T@Z/n;c=Z.T@y/n;b=np.linalg.solve(C,c);perf=(b*c).sum(0);one=(W@c)**2/np.einsum('ij,jk,ik->i',W,C,W)[:,None];return b,perf,one.mean(1).max(),one.mean(1).argmax()
b,perf,um,g=conta(np.arange(N));B=np.random.default_rng([58,V,S,10**9]);bs=[conta(B.integers(0,N,N)) for _ in range(2000)];ci=lambda x:np.percentile(x,[2.5,97.5],axis=0)
cI,cS,D=ci([x[0][0] for x in bs]),ci([x[0][1] for x in bs]),ci([x[1].mean()-x[2] for x in bs]);h1=(cS[0]>=.05).all()
h2=all(cI[1][j]<=-.05 for j,(r,s) in enumerate(CT) if r==0 and s>1) and all(cI[0][j]>=.05 for j,(r,s) in enumerate(CT) if r>=.5);h3=D[0]>=.05
print(f'versao {V} N={N} semente={S} | r(I, S) = {np.corrcoef(X.T)[0,1]:.3f}')
for j,(r,s) in enumerate(CT): print(f'rho {r:<4} blocos que funcionam {s}/4 | coef I {b[0,j]:+.3f} [{cI[0][j]:+.3f}, {cI[1][j]:+.3f}] | coef S {b[1,j]:+.3f} [{cS[0][j]:+.3f}, {cS[1][j]:+.3f}] | R2 perfil {perf[j]:.3f}')
print(f'R2 medio: perfil {perf.mean():.3f}, melhor numero unico {um:.3f} (angulo {np.degrees(G[g]):.0f}), diferenca {perf.mean()-um:.3f} [{D[0]:.3f}, {D[1]:.3f}]')
nm=['desfusao','aceitacao','eu-como-contexto','presente','valores','compromisso'];print('descritivo, correlacao de cada processo com I e S:',' | '.join(f'{n} {np.corrcoef(Q[:,k],X[:,0])[0,1]:+.2f} {np.corrcoef(Q[:,k],X[:,1])[0,1]:+.2f}' for k,n in enumerate(nm)))
if V==0: print('H1','cumprida' if h1 else 'NAO cumprida','| H2','cumprida' if h2 else 'NAO cumprida','| H3','cumprida' if h3 else 'NAO cumprida')
else: print('H4','cumprida' if h1 and h2 and h3 else 'NAO cumprida')
