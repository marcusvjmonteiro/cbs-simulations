"""Decisoes registradas. uso: python3 analise.py 4rede res4_rede_60x200_s1000000.csv | 4regra ... | python3 analise.py 6 res_60x200_s1000000.csv | python3 analise.py 3 res3_1x200_s1000000.csv"""
import sys,numpy as np
z=1.959963984540054
def wil(k,n):
    p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
r=np.loadtxt(sys.argv[2],delimiter=',')
if sys.argv[1]=='5':
    assert r.shape[1]==16;c=r[:,2:9].argmin(1);t=r[:,0];h=True
    for m in range(7):
        a=c[t==m];p,l,u=wil((a==m).sum(),len(a));h&=(m not in(1,2,5,6)) or l>=.8;print(f'F{m} n={len(a)} acerto {p:.4f} [{l:.4f}, {u:.4f}] convergencia {r[t==m][:,9:].mean():.4f} escolhas',np.bincount(a,minlength=7))
    print('H5','cumprida' if h else 'NAO cumprida');sys.exit()
if sys.argv[1] in('4rede','4regra'):
    rd=sys.argv[1]=='4rede';np_={True:[6,7,8,9,9,10,9,9],False:[5,6,7,7,7,8,7,10,7,7]}[rd];M=len(np_);assert r.shape[1]==2+2*M;P,T=map(int,sys.argv[2].split('_')[-2].split('x'))
    B=r[:,2:2+M];ch=B.argmin(1);cp=(B+np.array(np_)*(np.log(P)-np.log(P*T))).argmin(1);t=r[:,0];h1=h2=True;nm='N' if rd else 'L'
    prim=(2,3,4,5) if rd else(1,2,3,4,5,6,8,9);sem=(0,1,2,3,6,7) if rd else(0,1,2,8,9);cred=(4,5) if rd else(3,4,5,6,7)
    for m in range(M):
        a=ch[t==m];n=len(a);p,l,u=wil((a==m).sum(),n);tx=f'{nm}{m} n={n} acerto {p:.4f} [{l:.4f}, {u:.4f}]'
        if m in prim: h1&=l>=.8
        if m in sem: q,_,U=wil(np.isin(a,cred).sum(),n);h2&=U<=.05;tx+=f' | credito falso {q:.4f} ate {U:.4f}'
        print(tx,f'| com n=P {(cp[t==m]==m).mean():.4f} | convergencia {r[t==m][:,2+M:].mean():.4f} | escolhas',np.bincount(a,minlength=M))
    print('H1','cumprida' if h1 else 'NAO cumprida','| H2','cumprida' if h2 else 'NAO cumprida');sys.exit()
if sys.argv[1]=='6':
    assert r.shape[1]==20;ch=r[:,2:11].argmin(1);h1=h2=True
    for z2,nm in((0,'diminui'),(1,'aumenta')): # replicas pares: a perspectiva diminui o peso; impares: aumenta
        for m in range(9):
            q0=(r[:,0]==m)&(r[:,1]%2==z2);a=ch[q0];n=len(a);p,l,u=wil((a==m).sum(),n);w=max((wil((a==q).sum(),n)+(q,) for q in range(9) if q!=m))
            print(f'{nm} M{m} n={n} acerto {p:.4f} [{l:.4f}, {u:.4f}] | erro mais comum M{w[3]} {w[0]:.4f} ate {w[2]:.4f} | convergencia {r[q0][:,11:].mean():.4f}')
            if m in(3,4,5,6,8): h1&=l>=.8;h2&=w[2]<=.1
else:
    c={}
    for f in np.unique(r[:,1]):
        for L in(1,0):
            a=r[(r[:,0]==L)&(r[:,1]==f)];k=(a[:,3]==L).sum();c[L,f]=(*wil(k,len(a)),len(a));print('contingente' if L else 'residual',f,'n',len(a),'acerto %.4f [%.4f, %.4f]'%c[L,f][:3],'| vies G medio %.3f mediano %.3f | converge %.3f | zeta no limite %.3f | rejeita p %.3f zeta %.3f'%((a[:,7]-a[:,6]).mean(),np.median(a[:,7]-a[:,6]),a[:,10].mean(),a[:,11].mean(),a[:,8].mean(),a[:,9].mean()))
    h1=c[1,.1][1]>=.8 and c[0,.1][1]>=.8;(p,l,u,_),(q,L,U,_)=c[1,.1],c[1,0.];low=p-q-np.sqrt((p-l)**2+(U-q)**2);print('diferenca %.4f, limite inferior (Newcombe) %.4f'%(p-q,low));h2=low>=.05
print('H1','cumprida' if h1 else 'NAO cumprida','| H2','cumprida' if h2 else 'NAO cumprida')
