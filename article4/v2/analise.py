"""Decisao do Artigo 4, versao 2. uso: python3 analise.py ARQUIVO.csv   (replicas pares: sem tendencia no tempo; impares: com)"""
import sys,numpy as np
z=1.959963984540054
def wil(k,n): p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
r=np.loadtxt(sys.argv[1],delimiter=',');rd='rede' in sys.argv[1];M=8 if rd else 10;assert r.shape[1]==2+2*M;nm='N' if rd else 'L'
prim=(2,3,4,5) if rd else (1,2,3,4,5,6,8,9);ch=r[:,2:2+M].argmin(1);h1=h2=True
def cred(m): return ((4,5) if m==6 else (4,5,6)) if rd else (3,4,5,6,7)   # modelos que atribuem a mudanca a consequencia programada
for tr,tx in ((0,'sem tendencia'),(1,'com tendencia')):
    for m in range(M):
        q=(r[:,0]==m)&(r[:,1]%2==tr);a=ch[q];n=len(a);p,l,u=wil((a==m).sum(),n);t=f'{tx} {nm}{m} n={n} acerto {p:.4f} [{l:.4f}, {u:.4f}]'
        if m in prim: h1&=l>=.8
        if m in ((0,1,2,3,6,7) if rd else (0,1,2,8,9)): c,_,U=wil(np.isin(a,cred(m)).sum(),n);h2&=U<=.05;t+=f' | credito falso {c:.4f} ate {U:.4f}'
        print(t,f'| convergencia {r[q][:,2+M:].mean():.4f} | sem valor finito {(r[q][:,2:2+M]>=1e14).mean():.4f} | escolhas',np.bincount(a,minlength=M))
print('H1','cumprida' if h1 else 'NAO cumprida','| H2','cumprida' if h2 else 'NAO cumprida')
