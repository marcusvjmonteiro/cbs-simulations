"""Artigo 3. Esquiva mantida pela contingencia (p>pe) ou residual (p=pe). uso: python3 estudo3.py P T REPLICAS SEMENTE NUCLEOS
Modelo: logit P(esquiva)=b+H; H decai (d) e soma zeta*(Z-o) apos esquiva; Z muda (th) so na saida alternativa. Fracao f das ocasioes impoe a alternativa."""
import numpy as np,ctypes,sys,os,functools
from scipy.optimize import minimize
from scipy.stats import chi2
from multiprocessing import Pool
lib=ctypes.CDLL('./l3.so');lib.l3.restype=ctypes.c_double;pt=lambda a:a.ctypes.data_as(ctypes.c_void_p);lo=lambda x:1/(1+np.exp(-x))
xl=lambda k,n:0. if n==0 else sum(a*np.log(a/n) for a in(k,n-k) if a>0)
def one(a,P,T):
    live,f,k=a;R=np.random.default_rng([live,int(100*f),k,P,T]);n=P*T;U=R.uniform
    pe=U(.02,.15);p=U(.3,.8) if live else pe;th=np.array([U(-.5,.5),U(.4,1.2),U(.02,.15),U(.05,.3),U(.4,.9)])
    F=(R.random(n)<f).astype(np.int8);Y=np.zeros(n,np.int8);Oo=np.zeros(n,np.int8);bi=R.normal(0,.4,P);u1,u2=R.random(n),R.random(n);pp=np.array([p,pe])
    D=[pt(z) for z in(F,Y,Oo,bi,u1,u2,pp)];lib.l3(pt(th),P,T,*D,1);F=F  # gera
    tr=lambda z:np.array([z[0],z[1],np.exp(z[2]),lo(z[3]),lo(z[4])])
    g=lambda z:-lib.l3(pt(tr(z)),P,T,*D,0);bd=[(-4,4),(-3,5),(-6,1),(-5,5),(-5,5)]
    o=min((minimize(g,[0,s,-2.5,-1.5,.5],method='L-BFGS-B',bounds=bd) for s in(.3,1.)),key=lambda r:r.fun)
    o0=minimize(lambda z:g([z[0],0,-2.5,0,0]),[0.],method='L-BFGS-B',bounds=[(-4,4)])
    e=Y==1;n1,k1=int(e.sum()),int(Oo[e].sum());n0,k0=n-n1,int(Oo[~e].sum())
    lrp=2*(xl(k1,n1)+xl(k0,n0)-xl(k1+k0,n)) if n0 else 0.;lrz=2*(o0.fun-o.fun);c=chi2.ppf(.95,1);dif=(k0/n0-k1/max(n1,1)) if n0 else 0.
    G=o.x[1]*dif;verd=lrp>c and lrz>c and G>0
    return ','.join(map(str,[live,f,k,int(verd),int(k1/max(n1,1)<.5),n0/n,th[1]*(p-pe),G,int(lrp>c),int(lrz>c),int(o.success and o0.success),int(o.x[1]>4.99 or o.x[1]<-2.99)]))
if __name__=='__main__':
    P,T,N,S0,W=map(int,sys.argv[1:6]);FF=(0.,.05,.1,.2,.3);fn=f'res3_{P}x{T}_s{S0}.csv';L=[l for l in open(fn) if l.endswith('\n') and len(l.split(','))==12] if os.path.exists(fn) else [];open(fn,'w').writelines(L);done={tuple(l.split(',')[:3]) for l in L};J=[(l,f,k) for k in range(S0,S0+N) for l in(1,0) for f in FF if (str(l),str(f),str(k)) not in done]
    with Pool(W) as q,open(fn,'a') as h:
        for l in q.imap_unordered(functools.partial(one,P=P,T=T),J,chunksize=8): h.write(l+'\n')
    r=np.loadtxt(fn,delimiter=',');print(f'{P} pessoas x {T}');print('f | acerto contingencia | acerto residual | regra descritiva: acerto residual | fracao sem esquiva | vies G')
    for f in FF:
        a,b=[r[(r[:,0]==l)&(r[:,1]==f)] for l in(1,0)];print(f,(100*a[:,3].mean()).round(1),(100*(1-b[:,3]).mean()).round(1),(100*(1-b[:,4]).mean()).round(1),a[:,5].mean().round(2),b[:,5].mean().round(2),(a[:,7]-a[:,6]).mean().round(3))
