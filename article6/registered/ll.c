#include <math.h>
/* te, tx, tr em log: a perspectiva multiplica por exp(-t). t>0 diminui, t<0 aumenta. */
/* gen=1: het = matriz P x 5 (desvios: base, log tamanho, logit r, log |te|, log |tx| ou |tr|) */
static double lo(double x){return 1/(1+exp(-x));} static double lg(double p){return log(p/(1-p));}
static double sh(double p,double h){return p<=0?0:lo(lg(p)+h);}
double ll(const double*th,int P,int T,const signed char*C,signed char*Y,const signed char*Q,const signed char*V,const signed char*R1,const signed char*R2,const double*het,const double*U,int gen){
 double L=0;for(int i=0;i<P;i++){const double*h=het+5*i;double b0=th[0],b1=th[1],e=th[2],w=th[3],g=th[4],f=exp(-th[5]),sz=th[6],r=th[7],te=th[8],tx=th[9],tr=th[10];
  if(gen){b0+=h[0];b1+=h[0];e*=exp(h[1]);r=sh(r,h[2]);te*=exp(h[3]);tx*=exp(h[4]);tr*=exp(h[4]);}
  double mx=exp(-tx),me=exp(-te),mr=exp(-tr);double O[2]={0,0},A[2]={0,0},B[2]={0,0};
  for(int t=0;t<T;t++){int k=i*T+t,c=C[k];double p=1/(1+exp(-((c?b1:b0)+O[c]+g*O[1-c]+(R2[k]?mx:1)*(A[c]+B[1-c]))));
   if(gen)Y[k]=U[k]<p;L+=log((Y[k]?p:1-p)+1e-300);for(int z=0;z<2;z++){O[z]*=f;A[z]*=f;B[z]*=f;}
   if(Y[k]){double inc=e*V[k]+w;if(!Q[k])O[c]+=inc;else{inc*=sz*(R1[k]?me:1);A[c]+=inc;B[c]+=r*(R1[k]?mr:1)*inc;}}}}
 return L;}
