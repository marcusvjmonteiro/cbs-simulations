"""Artigo 5, estudo A. python3 limite.py N SEMENTE [VARIANTE 0|1|2|3]; 3 = modelo base com faixas largas. Antes: gcc -O3 -ffast-math -shared -fPIC limite.c -o limite.so -lm"""
import numpy as np,ctypes,sys
l=ctypes.CDLL('./limite.so');pt=lambda a:a.ctypes.data_as(ctypes.c_void_p);N,S=int(sys.argv[1]),int(sys.argv[2]);va=int(sys.argv[3]) if len(sys.argv)>3 else 0;T=300;rho=np.arange(11)/10;t6=np.arange(6)<3
A=np.zeros((2,N,11,4),np.float32);o=np.zeros(2)
for i in range(N):
    R=np.random.default_rng([57,S,i]);U=R.uniform;p=np.array([U(-1,1),U(.3,2),U(.3,1.5),U(.1,.6),U(.2,.8),U(.05,.2),U(.02,.15),0,0,va]);a=U(.05,.35,6);h=U(.65,.95,6)
    if va==3: p[:]=[U(-2,2),U(.1,4),U(.1,3),U(.05,1.2),U(.1,1.6),U(.02,.4),U(0,.3),0,0,0];a=U(0,.5,6);h=U(.5,1,6)
    u=R.random((T,4))
    pr=[np.ascontiguousarray(x) for x in(a,np.where(t6,h,a),np.where(t6,a,h),h)]
    for w in(0,1):
        p[8]=w
        for j,r in enumerate(rho):
            p[7]=r
            for k in range(4): l.limite(pt(p),pt(pr[k]),T,pt(u),pt(o));A[w,i,j,k]=o[1]
def wil(k,n,z=1.959964): p=k/n;c=(p+z*z/2/n)/(1+z*z/n);d=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n);return p,c-d,c+d
def cruz(m):
    """primeiro rho em que a media fica negativa, por interpolacao; 0 se ja comeca negativa, 1 se nunca fica"""
    j=np.where(m<0)[0];return 1. if len(j)==0 else 0. if j[0]==0 else (j[0]-1+m[j[0]-1]/(m[j[0]-1]-m[j[0]]))/10
D={(w,b):A[w,:,:,2*b+1]-A[w,:,:,2*b] for w in(0,1) for b in(0,1)} # efeito da abertura; b=1 rastreio alto
print('variante',va,'N',N);print('rho | informa: baixo, alto | controle: baixo, alto   (% em que a abertura melhora; media)')
for j,r in enumerate(rho): print(f'{r:.1f} | '+' | '.join(', '.join(f'{100*(D[w,b][:,j]>0).mean():5.1f}% {D[w,b][:,j].mean():+.4f}' for b in(0,1)) for w in(0,1)))
B=np.random.default_rng([58,S]);idx=[B.integers(0,N,N) for _ in range(2000)]
bs={k:np.array([cruz(d[i].mean(0)) for i in idx]) for k,d in D.items()};ic=lambda x:np.percentile(x,[2.5,97.5])
for k,d in D.items(): print('limite','controle' if k[0] else 'informa','rastreio','alto' if k[1] else 'baixo',round(cruz(d.mean(0)),4),ic(bs[k]).round(4))
p0=wil((D[0,1][:,0]>0).sum(),N);p1=wil((D[0,1][:,10]<0).sum(),N);d2=bs[0,1]-bs[0,0];d3=bs[1,1]-bs[0,1]
print('H1 ajuda em rho 0, atrapalha em rho 1 (rastreio alto):',np.round(p0,4),np.round(p1,4),'cumprida' if min(p0[1],p1[1])>=.8 else 'NAO cumprida')
print('H2 limite alto - baixo >= .05:',ic(d2).round(4),'cumprida' if ic(d2)[0]>=.05 else 'NAO cumprida')
print('H3 limite controle - informa >= .05 (rastreio alto):',ic(d3).round(4),'cumprida' if ic(d3)[0]>=.05 else 'NAO cumprida')
