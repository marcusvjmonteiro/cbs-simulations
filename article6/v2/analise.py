"""Decisao do Artigo 6, versao 2. uso: python3 analise.py ARQUIVO.csv   (k par: diminui, impar: aumenta; (k//2) impar: a pista tem tambem efeitos inespecificos)"""
import sys,numpy as np
z=1.959963984540054
def wil(k,n): p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
r=np.loadtxt(sys.argv[1],delimiter=',');assert r.shape[1]==20;ch=r[:,2:11].argmin(1);h1=h2=h3=True
for pu,tp in ((0,'sem inespecifico'),(1,'com inespecifico')):
    for d,td in ((0,'diminui'),(1,'aumenta')):
        for m in range(9):
            q=(r[:,0]==m)&(r[:,1]%2==d)&((r[:,1]//2)%2==pu);a=ch[q];n=len(a);p,l,u=wil((a==m).sum(),n);w=max(wil((a==j).sum(),n)+(j,) for j in range(9) if j!=m);t=f'{tp}, {td} M{m} n={n} acerto {p:.4f} [{l:.4f}, {u:.4f}] | erro mais comum M{w[3]} {w[0]:.4f} ate {w[2]:.4f}'
            if m in (3,4,5,6,8): h1&=l>=.8;h2&=w[2]<=.1
            if m<3: c,_,U=wil((a>=3).sum(),n);h3&=U<=.05;t+=f' | perspectiva falsa {c:.4f} ate {U:.4f}'
            print(t,f'| convergencia {r[q][:,11:].mean():.4f} | sem valor finito {(r[q][:,2:11]>=1e14).mean():.4f}')
for h,n in ((h1,'H1'),(h2,'H2'),(h3,'H3')): print(n,'cumprida' if h else 'NAO cumprida')
