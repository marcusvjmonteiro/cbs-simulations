"""Decisao do Artigo 5, versao 2, Estudo B (H5 e H6). uso: python3 analise.py res5_60x200_s1000000.csv"""
import sys,numpy as np
z=1.959963984540054
def wil(k,n): p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
r=np.loadtxt(sys.argv[1],delimiter=',');assert r.shape[1]==18;ch=np.where(np.isfinite(r[:,2:10]),r[:,2:10],1e15).argmin(1);h5=h6=True;nm=['nada','I','S','I+S','sofrimento','I+sofrimento','S+sofrimento','I+S+sofrimento']
for m in range(8):
    q=r[:,0]==m;a=ch[q];n=len(a);p,l,u=wil((a==m).sum(),n);h5&=l>=.8;t=f'{nm[m]:16s} n={n} acerto {p:.4f} [{l:.4f}, {u:.4f}]'
    for bit,x in ((1,'I'),(2,'S')):
        if not m&bit: c,_,U=wil((a&bit>0).sum(),n);h6&=U<=.05;t+=f' | {x} falso {c:.4f} ate {U:.4f}'
    print(t,f'| convergencia {r[q][:,10:].mean():.4f} | sem valor finito {(~np.isfinite(r[q][:,2:10])).mean():.4f} | escolhas',np.bincount(a,minlength=8))
print('H5','cumprida' if h5 else 'NAO cumprida','| H6','cumprida' if h6 else 'NAO cumprida')
