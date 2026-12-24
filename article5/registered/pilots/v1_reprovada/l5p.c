#include <math.h>
#include <string.h>
static double lo(double x){return 1/(1+exp(-x));}
/* Teste A: seis processos (0..1) como entradas; saidas I, S e adaptacao, medidas no comportamento.
 p: b fus alc med rel e dl we | pr: desfusao aceitacao presente eu_contexto valores compromisso
 Evento privado c (prob .5). Acao valorizada (Y=1) ou afastar-se. Funciona por blocos de 25. U: T x 3 uniformes comuns a todas as versoes. */
void mapa(const double*p,const double*pr,int T,const double*U,double*o){
 double b=p[0],f=exp(-p[6]),H=0,Hc[2]={0,0},A=0,W=0,sI=0,L1=0,L0=0,ad=0;int n1=0,n0=0;
 for(int t=0;t<T;t++){int c=U[3*t]<.5,ok=((t/25)%2==0);if(p[8]>0&&c)ok=0;/* p[9]=1: o contato com o presente tambem separa a aprendizagem por ocasiao com e sem o evento. p[8]=1: o evento privado avisa de perigo real; agir da errado quando ele aparece */
  /* controle do evento privado: funcao derivada (fusao) + autoavaliacao (alcance), mais esquiva aprendida por alivio */
  double I=p[1]*(1-pr[0])+p[2]*(1-pr[3])+A, g=p[9]*pr[2],x0=b+1.5*pr[4]+W+(1-g)*H+g*Hc[c],x=x0-(c?I:0),q=lo(x);
  if(t>=50){sI+=I;if(t%25>=10){if((t/25)%2==0){L1+=x0;n1++;}else{L0+=x0;n0++;}ad+=ok?q:1-q;}}
  int y=U[3*t+1]<q;H*=f;Hc[0]*=f;Hc[1]*=f;A*=f;W*=f;
  if(y){{double a=p[5]*pr[2]*(ok?1:-1);H+=a;Hc[c]+=a;}W+=p[7]*pr[5];}else if(c)A+=p[4]*(1-pr[1]);}
 o[0]=sI/(T-50);o[1]=L1/n1-L0/n0;o[2]=ad/(n1+n0);}
/* Teste B. th: b I e d be sdb. c evento, V funciona +-1, D sofrimento observado */
static const double X7[7]={-3.750439717725742,-2.366759410734541,-1.154405394739968,0,1.154405394739968,2.366759410734541,3.750439717725742},W7[7]={0.000548268855972,0.030757123967586,0.240123178605013,0.457142857142857,0.240123178605013,0.030757123967586,0.000548268855972};
double perfil(const double*th,int P,int T,const signed char*C,const signed char*V,const double*D,signed char*Y,const double*het,const double*U,int gen){
 double L=0;for(int i=0;i<P;i++){double b=th[0],I=th[1],e=th[2],f=exp(-th[3]),be=th[4];if(gen){b+=het[4*i];I+=het[4*i+1]*(I!=0);e*=exp(het[4*i+2]);be*=exp(het[4*i+3]);}
  double H=0,l[7]={0};for(int t=0;t<T;t++){int k=i*T+t;double x=b-I*C[k]-be*D[k]+H;if(gen)Y[k]=U[k]<lo(x);else for(int j=0;j<7;j++){double z=x+th[5]*X7[j];l[j]-=log1p(exp(Y[k]?-z:z));}H*=f;if(Y[k])H+=e*V[k];}
  if(!gen){double m=l[0],s=0;for(int j=1;j<7;j++)if(l[j]>m)m=l[j];for(int j=0;j<7;j++)s+=W7[j]*exp(l[j]-m);L+=m+log(s);}}return L;}
