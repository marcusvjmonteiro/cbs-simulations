#include <math.h>
static double lo(double x){return 1/(1+exp(-x));}
/* p[8]=1: controle, mesma quantidade de falhas, sem relacao com o evento. p[9] variante: 0 base; 1 memoria unica; 2 valores como empurrao constante.
 Versao 2, apos auditoria. p: b fus alc rel e dl we rho | pr: desfusao aceitacao eu_contexto | presente valores compromisso
 rho: em quantas ocasioes com o evento privado agir da errado (0 = o evento nao informa nada alem do bloco; 1 = sempre).
 Memoria por contexto; valores ampliam o peso da consequencia da acao; compromisso cresce quando a acao funciona e cai quando nao.
 I = queda da log-chance da acao com o evento, medida no mesmo momento, com tudo o que foi aprendido. */
void limite(const double*p,const double*pr,int T,const double*U,double*o){
 int va=(int)p[9];double f=exp(-p[5]),H[2]={0,0},W=0,A=0,sI=0,ad=0;int n=0;
 for(int t=0;t<T;t++){int c=U[4*t]<.5,ok=(t/25)%2==0;if(p[8]>0?U[4*t+3]<p[7]*.5:(c&&U[4*t+3]<p[7]))ok=0;
  double b=p[0]+(va==2?1.5*pr[4]:0),L0=b+W+H[0],L1=b+W+H[va==1?0:1]-p[1]*(1-pr[0])-p[2]*(1-pr[2])-A,q=lo(c?L1:L0);
  if(t>=50){sI+=L0-L1;ad+=ok?q:1-q;n++;}
  int y=U[4*t+1]<q;H[0]*=f;H[1]*=f;W*=f;A*=f;
  if(y){H[va==1?0:c]+=p[4]*pr[3]*(va==2?1:1+pr[4])*(ok?1:-1);W+=p[6]*pr[5]*(ok?1:-1);}else if(c)A+=p[3]*(1-pr[1]);}
 o[0]=sI/n;o[1]=ad/n;}
