#include <math.h>
static double lo(double x){return x>0?1/(1+exp(-x)):exp(x)/(1+exp(x));}
/* Artigo 5, versao 2, Estudo A. Uma pessoa simulada num contexto; nada aqui e estimado.
p: b f a z e d w ; q: desfusao, aceitacao, eu-como-contexto, presente, valores, compromisso (0 a 1)
rho: chance de agir falhar quando o evento esta presente e agir funcionaria; share: 1, 2 ou 3 de cada 4 blocos de 25 ocasioes funcionam
u: T x 4 uniformes. o[0] = I, queda media da log-chance da acao com o evento presente; o[1] = S, log-chance media da acao nas 10 ultimas ocasioes
dos blocos que funcionam menos a dos que nao funcionam (media entre com e sem evento); o[2] = adaptacao; o[3] = proporcao em que agir era o certo. Tudo a partir da ocasiao 51. */
void flex(const double*p,const double*q,double rho,int share,int T,const double*u,double*o){
 double H[2]={0,0},W=0,A=0,f=exp(-p[5]),I=0,ad=0,cer=0,s[2]={0,0};int n=0,m[2]={0,0};
 for(int t=0;t<T;t++){int c=u[4*t]<.5,bl=t/25,bom=share==2?bl%2==0:share==1?bl%4==0:bl%4!=3,ok=bom&&!(c&&u[4*t+3]<rho);
  double base=p[0]+W,ev=p[1]*(1-q[0])+p[2]*(1-q[2])+A,x0=base+H[0],x1=base+H[1]-ev,pr=lo(c?x1:x0);
  if(t>=50){I+=x0-x1;ad+=ok?pr:1-pr;cer+=ok;n++;if(t%25>=15){s[bom]+=(x0+x1)/2;m[bom]++;}}
  int y=u[4*t+1]<pr;H[0]*=f;H[1]*=f;W*=f;A*=f;double sg=ok?1:-1;
  if(y){H[c]+=p[4]*q[3]*(1+q[4])*sg;W+=p[6]*q[5]*sg;}else if(c)A+=p[3]*(1-q[1]);}
 o[0]=I/n;o[1]=s[1]/m[1]-s[0]/m[0];o[2]=ad/n;o[3]=cer/n;}
