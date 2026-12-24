"""Artigo 4. uso: python3 estudo4.py rede|regra P T REPLICAS PRIMEIRA_SEMENTE NUCLEOS  (retoma se cair)
Antes: gcc -O3 -march=native -ffast-math -shared -fPIC l4.c -o l4.so -lm"""
import numpy as np,ctypes,sys,os,functools
from scipy.optimize import minimize
from multiprocessing import Pool
lib=ctypes.CDLL('./l4.so');lib.rede.restype=lib.regra.restype=ctypes.c_double;pt=lambda a:a.ctypes.data_as(ctypes.c_void_p)
# modelo: (parametros livres extras, tipo, porta)
RE=[([],0,0),(['ga'],1,0),(['ga','dm'],2,0),(['ga','dm','w'],2,1),(['ga','dm','ep'],2,1),(['ga','dm','w','ep'],2,1),(['ga','dm','ep'],2,0),(['ga','dm','w'],2,0)]
RG=[[],['u'],['u','w'],['u','ek'],['u','et'],['u','ek','et'],['u','w','ek','et']]
FX={'ga':(-1,.5),'dm':(.6,1.5),'w':(.2,.5),'ep':(.4,1.),'u':(.4,1.2),'ek':(.4,1.),'et':(.4,1.)}
def full(est,z,m):
    if est=='rede':
        ex,tp,po=RE[m];d=dict(zip(ex,z[6:]));return np.array([z[0],z[1],np.exp(z[2]),z[3],d.get('ga',0),d.get('dm',0),d.get('w',0),d.get('ep',0),tp,po,z[4],z[5]],float)
    d=dict(zip(RG[m],z[5:]));return np.array([z[0],z[1],np.exp(z[2])]+[d.get(k,0) for k in('u','w','ek','et')]+[z[3],z[4]],float)
def one(a,est,P,T):
    m,k=a;R=np.random.default_rng([4 if est=='rede' else 5,m,k,P,T]);n=P*T;U=R.uniform;ex=RE[m][0] if est=='rede' else RG[m]
    z=[U(-.5,.5),U(.5,1.2),np.log(U(.02,.1))]+([U(-.5,.5)] if est=='rede' else [])+[0,0]+[U(*FX[x]) for x in ex]
    i8=lambda x:x.astype(np.int8);K1=i8(R.integers(0,3,n) if est=='rede' else R.random(n)<.5);Q=i8(R.integers(0,3,n));V=i8(2*(R.random(n)<.5)-1);F=i8(R.random(n)<.5);Y=np.zeros(n,np.int8)
    s=[.4,.3,.4,.4,.3,.3] if est=='rede' else [.4,.3,.25,.3,.3,.3];het=R.normal(0,1,(P,6))*np.array(s);Un=R.random(n);D=[pt(x) for x in(K1,Q,V,F,Y,het,Un)];fn=getattr(lib,est)
    fn(pt(full(est,np.array(z),m)),P,T,*D,1);bic=[];cv=[]
    for q in range(len(RE if est=='rede' else RG)):
        e2=RE[q][0] if est=='rede' else RG[q];x0=[0,.7,-3.]+([0] if est=='rede' else [])+[.3,.3]+[{'ga':0,'dm':.8}.get(x,.3) for x in e2];bd=[(-4,4),(-1,4),(-7,1)]+([(-4,4)] if est=='rede' else [])+[(0,3)]*2+[(-6,6) if x=='ga' else(-4,6) for x in e2]
        o=minimize(lambda v:-fn(pt(full(est,v,q)),P,T,*D,0),x0,method='L-BFGS-B',bounds=bd);b=2*o.fun+len(x0)*np.log(n);bic.append(b if np.isfinite(b) else 1e15);cv.append(int(o.success))
    return ','.join(map(str,[m,k]+[round(x,4) for x in bic]+cv))
if __name__=='__main__':
    est=sys.argv[1];P,T,N,S0,W=map(int,sys.argv[2:7]);M=len(RE if est=='rede' else RG);fn=f'res4_{est}_{P}x{T}_s{S0}.csv'
    L=[l for l in open(fn) if l.endswith('\n') and len(l.split(','))==2+2*M] if os.path.exists(fn) else [];open(fn,'w').writelines(L);done={tuple(l.split(',')[:2]) for l in L}
    J=[(m,k) for k in range(S0,S0+N) for m in range(M) if (str(m),str(k)) not in done]
    with Pool(W) as p,open(fn,'a') as f:
        for l in p.imap_unordered(functools.partial(one,est=est,P=P,T=T),J,chunksize=4): f.write(l+'\n')
    r=np.loadtxt(fn,delimiter=',');C=np.zeros((M,M))
    for x in r: C[int(x[0]),x[2:2+M].argmin()]+=1
    print(fn,'n por modelo',int(C.sum(1)[0]),'convergencia',r[:,2+M:].mean().round(3));print((100*C/C.sum(1,keepdims=True)).round(0).astype(int))
