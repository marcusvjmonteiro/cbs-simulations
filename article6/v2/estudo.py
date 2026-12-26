"""Artigo 6, versao 2: todo modelo ajustado tem os efeitos inespecificos da pista (empurrao na resposta; mudanca de todos os incrementos na consequencia; de todos os pesos na escolha); metade dos dados tambem. uso: python3 estudo.py P T REPLICAS PRIMEIRA_SEMENTE NUCLEOS   (retoma de onde parou; grava uma linha por conjunto)
Replica k: k par, a perspectiva diminui o peso; impar, aumenta (M7 so diminui). (k//2) impar: a pista tem tambem os tres efeitos inespecificos.
Antes: gcc -O3 -shared -fPIC ll.c -o ll.so -lm"""
import numpy as np,ctypes,sys,os,functools
from scipy.optimize import minimize
from multiprocessing import Pool
lib=ctypes.CDLL('./ll.so');lib.ll.restype=ctypes.c_double
pt=lambda a:a.ctypes.data_as(ctypes.c_void_p);lo=lambda x:1/(1+np.exp(-np.clip(x,-30,30)));lg=lambda p:np.log(p/(1-p));UP=.8
EX={0:[],1:['s'],2:['r'],3:['te'],4:['tx'],5:['r','te'],6:['r','tx'],7:['r','tr'],8:['r','te','tx']}
def full(u,m):
    b0,b1,e,w,g_,ld=u[:6];g=lo(g_);d={'r':g,'te':0,'tx':0,'tr':0};sz=1.
    for k,v in zip(EX[m],u[9:]):
        if k=='s': sz=np.exp(v);d['r']=lo(g_+v)
        elif k=='r': d[k]=lo(v)
        else: d[k]=v
    return np.array([b0,b1,e,w,g,np.exp(ld),sz,d['r'],d['te'],d['tx'],d['tr'],u[6],u[7],u[8]])
def one(a,P,T):
    m,k=a;R=np.random.default_rng([63,m,k,P,T]);n=P*T;U=R.uniform
    u=[U(-.7,.7),U(-.7,.7),U(.5,1.2),U(-.2,.2),lg(U(.1,.35)),np.log(U(.05,.2)),0.,0.,0.]
    if (k//2)%2: u[6:]=[R.choice([-1,1])*U(.4,1.),R.choice([-1,1])*U(.3,.8),R.choice([-1,1])*U(.3,.8)]
    for x in EX[m]: u.append(R.choice([-1,1])*U(.7,1.6) if x=='s' else lg(U(.65,.95)) if x=='r' else(-U(.3,.8) if k%2 and x!='tr' else U(.7,2.)))
    c=lambda p:(R.random(n)<p).astype(np.int8);C,Y,Q,R1,R2=c(.5),c(.5),c(.5),c(.5),c(.5);V=(2*c(.6)-1).astype(np.int8);H1,H2=R1*c(UP),R2*c(UP)
    het=R.normal(0,1,(P,8))*np.array([.4,.3,.5,.3,.3,.3,.15,.15]);Un=R.random(n);base=[pt(z) for z in(C,Y,Q,V)];rest=[pt(het),pt(Un)]
    lib.ll(pt(full(np.array(u),m)),P,T,*base,pt(H1),pt(H2),*rest,1);out=[];cv=[]
    for q in range(9):
        o=minimize(lambda z:-lib.ll(pt(full(z,q)),P,T,*base,pt(R1),pt(R2),*rest,0),[0,0,.7,0,-1.2,-2.2,0,0,0]+[.5 if x=='r' else .1 for x in EX[q]],method='L-BFGS-B',bounds=[(-4,4)]*2+[(.01,4),(-3,3),(-5,5),(-6,1),(-4,4),(-3,3),(-3,3)]+[(-6,6) if x=='r' else(-4,4) for x in EX[q]])
        b=2*o.fun+len(o.x)*np.log(n);out.append(b if np.isfinite(b) else 1e15);cv.append(int(o.success))
    return ','.join(map(str,[m,k]+[round(x,4) for x in out]+cv))
if __name__=='__main__':
    P,T,N,S0,W=map(int,sys.argv[1:6]);fn=f'res_{P}x{T}_s{S0}.csv';done=set()
    if os.path.exists(fn): L=[l for l in open(fn) if l.endswith('\n') and len(l.split(','))==20];open(fn,'w').writelines(L);done={tuple(l.split(',')[:2]) for l in L}
    jobs=[(m,k) for k in range(S0,S0+N) for m in range(9) if (str(m),str(k)) not in done]
    with Pool(W) as p,open(fn,'a') as f:
        for l in p.imap_unordered(functools.partial(one,P=P,T=T),jobs,chunksize=4): f.write(l+'\n');f.flush()
