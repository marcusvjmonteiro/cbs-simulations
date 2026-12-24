"""Artigo 5. python3 estudo5.py mapa N SEMENTE | python3 estudo5.py perfil P T REPLICAS PRIMEIRA_SEMENTE NUCLEOS
Antes: gcc -O3 -ffast-math -shared -fPIC l5.c -o l5.so -lm"""
import numpy as np,ctypes,sys,os,functools
from scipy.optimize import minimize
from multiprocessing import Pool
lib=ctypes.CDLL('./l5p.so');lib.perfil.restype=ctypes.c_double;pt=lambda a:a.ctypes.data_as(ctypes.c_void_p)
NM=['desfusao','aceitacao','presente','eu-contexto','valores','compromisso']
def mapa(N,S):
    R=np.random.default_rng([55,S]);T=300;o=np.zeros(3);res=np.zeros((N,9,3))
    for i in range(N):
        U=R.uniform;p=np.array([U(-1,1),U(.3,2),U(.3,1.5),0,U(.1,.6),U(.2,.8),U(.05,.2),U(.02,.15),float(sys.argv[4]),float(sys.argv[5])]);lo=R.uniform(.05,.35,6);hi=R.uniform(.65,.95,6);u=R.random((T,3))
        V=[lo]+[np.where(np.arange(6)==j,hi,lo) for j in range(6)]+[hi,(lo+hi)/2]
        for j,pr in enumerate(V): lib.mapa(pt(p),pt(np.ascontiguousarray(pr)),T,pt(u),pt(o));res[i,j]=o
    d=res[:,1:8]-res[:,:1];tol=1e-9
    print('N',N,'| colunas: I cai, S sobe, adaptacao sobe, adaptacao PIORA mais de .01 (%); mudanca media da adaptacao')
    for j,n in enumerate(NM+['OS SEIS']):
        x=d[:,j];print(f'{n:12s} {100*(x[:,0]<-tol).mean():6.1f} {100*(x[:,1]>tol).mean():6.1f} {100*(x[:,2]>tol).mean():6.1f} {100*(x[:,2]<-.01).mean():6.1f} {x[:,2].mean():+.3f}')
    print('os seis: I cai E S sobe',round(100*((d[:,6,0]<-tol)&(d[:,6,1]>tol)).mean(),1),'%')
    
# F0 nada F1 numero unico F2 sofrimento F3 I F4 S F5 I+S F6 I+S+sofrimento
MD=[[],['f'],['be'],['I'],['e'],['I','e'],['I','e','be']];FX={'f':(.2,.8),'be':(.4,1.),'I':(.5,1.5),'e':(.4,1.)};K=1.6
def full(z,m):
    d=dict(zip(MD[m],z[3:]));I,e=d.get('I',0),d.get('e',0)
    if 'f' in d: I,e=K*(1-d['f']),K*.6*d['f']
    return np.array([z[0],I,e,np.exp(z[1]),d.get('be',0),z[2]],float)
def one(a,P,T):
    m,k=a;R=np.random.default_rng([56,m,k,P,T]);n=P*T;U=R.uniform;z=np.array([U(-.5,.8),np.log(U(.02,.1)),0]+[U(*FX[x]) for x in MD[m]])
    D=R.normal(size=n);C=(.75*D+np.sqrt(1-.75**2)*R.normal(size=n)>0).astype(np.int8);blo=np.repeat(R.integers(0,2,(P,T//20+1)),20,1)[:,:T];V=(2*blo-1).astype(np.int8).ravel();Y=np.zeros(n,np.int8)
    het=R.normal(size=(P,4))*[.4,.3,.3,.3];Q=[pt(x) for x in(np.ascontiguousarray(C),np.ascontiguousarray(V),D,Y,het,R.random(n))];keep=(C,V,D,Y,het)
    un=R.random(n);Q=[pt(C),pt(V),pt(D),pt(Y),pt(het),pt(un)];lib.perfil(pt(full(z,m)),P,T,*Q,1);bic=[];cv=[]
    for q in range(7):
        x0=[0,-3.,.3]+[{'f':.5}.get(x,.4) for x in MD[q]];bd=[(-4,4),(-7,1),(0,3)]+[(-1,2) if x=='f' else(-4,6) for x in MD[q]]
        o=minimize(lambda v:-lib.perfil(pt(full(v,q)),P,T,*Q,0),x0,method='L-BFGS-B',bounds=bd);bic.append(2*o.fun+len(x0)*np.log(n) if np.isfinite(o.fun) else 1e15);cv.append(int(o.success))
    return ','.join(map(str,[m,k]+[round(x,4) for x in bic]+cv))
if __name__=='__main__':
    if sys.argv[1]=='mapa': mapa(int(sys.argv[2]),int(sys.argv[3]));sys.exit()
    P,T,N,S0,W=map(int,sys.argv[2:7]);fn=f'res5_{P}x{T}_s{S0}.csv';L=[l for l in open(fn) if l.endswith('\n') and len(l.split(','))==16] if os.path.exists(fn) else [];open(fn,'w').writelines(L);done={tuple(l.split(',')[:2]) for l in L}
    J=[(m,k) for k in range(S0,S0+N) for m in range(7) if (str(m),str(k)) not in done]
    with Pool(W) as p,open(fn,'a') as f:
        for l in p.imap_unordered(functools.partial(one,P=P,T=T),J,chunksize=4): f.write(l+'\n');f.flush()
    r=np.loadtxt(fn,delimiter=',');C=np.array([np.bincount(r[r[:,0]==m][:,2:9].argmin(1),minlength=7) for m in range(7)]);print(fn,'convergencia',r[:,9:].mean().round(3));print((100*C/C.sum(1,keepdims=True)).round(0).astype(int))
