#include <math.h>
#define NM 25
static inline double lo(double x){return 1/(1+exp(-x));}
/* Quadratura de Gauss-Hermite para desvios normais entre pessoas */
static const double X7[7]={-3.750439717725742,-2.366759410734541,-1.154405394739968,0,1.154405394739968,2.366759410734541,3.750439717725742},W7[7]={0.000548268855972,0.030757123967586,0.240123178605013,0.457142857142857,0.240123178605013,0.030757123967586,0.000548268855972};
static const double X5[5]={-2.856970013872806,-1.355626179974266,0,1.355626179974266,2.856970013872806},W5[5]={0.011257411327721,0.222075922005613,0.533333333333333,0.222075922005613,0.011257411327721};
typedef struct{int n;double pr[NM],lg;int c;}Ac;
static inline void ini(Ac*a,int n,const double*w){a->n=n;a->lg=0;a->c=0;for(int j=0;j<n;j++)a->pr[j]=w[j];}
static inline void add(Ac*a,double x,int y,const double*dv){double s=y?-1:1;int n=a->n;for(int j=0;j<n;j++)a->pr[j]/=1+exp(s*(x+dv[j]));if(++a->c==40){double m=0;for(int j=0;j<n;j++)m+=a->pr[j];a->lg+=log(m+1e-300);for(int j=0;j<n;j++)a->pr[j]/=(m+1e-300);a->c=0;}}
static double fim(Ac*a){double m=0;for(int j=0;j<a->n;j++)m+=a->pr[j];return a->lg+log(m+1e-300);}
/* Versao 2: th[12] = tendencia no tempo c, somada a forca G onde G age: c*(t/T - .5). */
/* het: P x 7 desvios (so na geracao; o 7o e o de c). rede th: b e d br gam dm w eps tipo porta sdb sdbr. K1 0 direto 1 relacional 2 sonda; Q 0 igual 1 oposto 2 mais que; dm = razao k>1 */
double rede(const double*th,int P,int T,const signed char*K1,const signed char*Q,const signed char*V,const signed char*F,signed char*Y,const double*het,const double*U,int gen){
 double L=0,d1[7],d2[7];for(int j=0;j<7;j++){d1[j]=th[10]*X7[j];d2[j]=th[11]*X7[j];}
 for(int i=0;i<P;i++){const double*h=het+7*i;double b=th[0],e=th[1],f=exp(-th[2]),br=th[3],ga=th[4],dm=th[5],w=th[6],ep=th[7];int tp=(int)th[8],po=(int)th[9];double ct=th[12];
  if(gen){if(ct!=0)ct+=h[6];b+=h[0];e*=exp(h[1]);br+=h[2];ga+=h[3];w*=exp(h[4]);ep*=exp(h[5]);}double H=0,G=0;Ac A,B;ini(&A,7,W7);ini(&B,7,W7);
  for(int t=0;t<T;t++){int k=i*T+t;double x,q=ct*((double)t/T-.5);if(K1[k]==0)x=b+H;else if(K1[k]==1)x=br+G+q;else{double g=lo(ga+(po?G+q:0));x=b+(tp==0?0:tp==1?g*H:Q[k]==1?-g*H:Q[k]==2?g*dm*H:g*H);}
   if(gen)Y[k]=U[k]<lo(x);else if(K1[k]==1)add(&B,x,Y[k],d2);else add(&A,x,Y[k],d1);H*=f;G*=f;if(Y[k]){if(K1[k]==0)H+=e*V[k];if(K1[k]==1)G+=w+ep*F[k];}}
  if(!gen)L+=fim(&A)+fim(&B);}return L;}
/* regra th: b e d u w ek et sdb sdu ev la ka (la: a regra distorce a aprendizagem; ka: a regra enfraquece o peso na escolha). K1 regra presente; V valor do resultado +-1; F consequencia social +-1; Q previsao da regra confirmada +-1 */
double regra(const double*th,int P,int T,const signed char*K1,const signed char*Q,const signed char*V,const signed char*F,signed char*Y,const double*het,const double*U,int gen){
 double L=0,w2[25],d[2][25];for(int a=0;a<5;a++)for(int c=0;c<5;c++){w2[5*a+c]=W5[a]*W5[c];d[0][5*a+c]=th[7]*X5[a];d[1][5*a+c]=th[7]*X5[a]+th[8]*X5[c];}
 for(int i=0;i<P;i++){const double*h=het+7*i;double b=th[0],e=th[1],f=exp(-th[2]),u=th[3],w=th[4],ek=th[5],et=th[6],ev=th[9],la=th[10],ka=th[11],ct=th[12];
  if(gen){if(ct!=0)ct+=h[6];b+=h[0];e*=exp(h[1]);u+=h[2];w*=exp(h[3]);ek*=exp(h[4]);et*=exp(h[5]);ev*=exp(h[5]);if(la>0)la=lo(log(la/(1-la))+h[3]);if(ka>0)ka=lo(log(ka/(1-ka))+h[3]);}double H=0,G=0;Ac A;ini(&A,25,w2);
  for(int t=0;t<T;t++){int k=i*T+t;double x=b+(K1[k]?(1-ka)*H+u+G+ct*((double)t/T-.5):H);if(gen)Y[k]=U[k]<lo(x);else add(&A,x,Y[k],d[(int)K1[k]]);H*=f;G*=f;if(Y[k]){H+=e*V[k]*(K1[k]?1+la*Q[k]:1);if(K1[k])G+=w+ek*F[k]+et*Q[k]+ev*V[k];}}
  if(!gen)L+=fim(&A);}return L;}
