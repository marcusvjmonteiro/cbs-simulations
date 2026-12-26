"""Artigo 5, versao 2, Estudo B. python3 estudo5.py perfil P T REPLICAS PRIMEIRA_SEMENTE NUCLEOS  (retoma se cair)
Antes: gcc -O3 -shared -fPIC perfil.c -o perfil.so -lm
Oito modelos: todas as combinacoes de interferencia (I), sensibilidade (e) e sofrimento geral (be). Modelo m: bit 1 = I, bit 2 = e, bit 4 = be."""
import numpy as np,ctypes,sys,os,functools
from scipy.optimize import minimize
from multiprocessing import Pool
lib=ctypes.CDLL('./perfil.so');lib.perfil.restype=ctypes.c_double;pt=lambda a:a.ctypes.data_as(ctypes.c_void_p)
MD=[[x for i,x in enumerate(('I','e','be')) if m>>i&1] for m in range(8)];FX={'be':(.4,1.),'I':(.5,1.5),'e':(.4,1.)}
def nomes(m): return ['b','sd']+MD[m]+(['ld'] if 'e' in MD[m] else [])   # sem aprendizagem nao ha decaimento a estimar
def full(z,m): d=dict(zip(nomes(m),z));return np.array([d['b'],d.get('I',0),d.get('e',0),np.exp(d.get('ld',-3.)),d.get('be',0),d['sd']],float)
X0={'b':0,'sd':.3,'I':.4,'e':.4,'be':.4,'ld':-3.};BD={'b':(-8,8),'sd':(0,3),'I':(-4,6),'e':(-4,6),'be':(-4,6),'ld':(-7,1)}
def one(a,P,T):
    m,k=a;R=np.random.default_rng([57,m,k,P,T]);n=P*T;U=R.uniform;v={'b':U(-.5,.8),'ld':np.log(U(.02,.1)),'sd':0,**{x:U(*FX[x]) for x in MD[m]}};z=[v[x] for x in nomes(m)]
    D=R.normal(size=n);C=(.75*D+np.sqrt(1-.75**2)*R.normal(size=n)>0).astype(np.int8);V=(2*np.repeat(R.integers(0,2,(P,T//20+1)),20,1)[:,:T]-1).astype(np.int8).ravel();Y=np.zeros(n,np.int8)
    het=np.ascontiguousarray(R.normal(size=(P,4))*[.4,.3,.3,.3]);un=R.random(n);Q=[pt(x) for x in(C,V,D,Y,het,un)];lib.perfil(pt(full(z,m)),P,T,*Q,1);bic=[];cv=[]
    for q in range(8):
        w=nomes(q);o=min((minimize(lambda v:-lib.perfil(pt(full(v,q)),P,T,*Q,0),[X0[x]*s if x in FX else X0[x] for x in w],method='L-BFGS-B',bounds=[BD[x] for x in w]) for s in(1,2.)),key=lambda o:o.fun)
        bic.append(2*o.fun+len(w)*np.log(n));cv.append(int(o.success))
    return ','.join(map(str,[m,k]+[round(x,4) for x in bic]+cv))
if __name__=='__main__':
    P,T,N,S0,W=map(int,sys.argv[2:7]);fn=f'res5_{P}x{T}_s{S0}.csv';L=[l for l in open(fn) if l.endswith('\n') and len(l.split(','))==18] if os.path.exists(fn) else [];open(fn,'w').writelines(L);done={tuple(l.split(',')[:2]) for l in L}
    J=[(m,k) for k in range(S0,S0+N) for m in range(8) if (str(m),str(k)) not in done]
    with Pool(W) as p,open(fn,'a') as f:
        for l in p.imap_unordered(functools.partial(one,P=P,T=T),J,chunksize=4): f.write(l+'\n');f.flush()
