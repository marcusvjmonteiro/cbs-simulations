#include <math.h>
static double lo(double x){return 1/(1+exp(-x));}
/* het: P x 6 desvios normais ja escalados. gen=1 gera Y. */
/* rede. th: b e d br gam dm w eps tipo(0 sem,1 semelhanca,2 relacao) porta(1: G controla a transferencia). K1: 0 direto 1 relacional 2 sonda; Q pista 0 igual 1 oposto 2 mais; V +-1; F consequencia do acerto */
double rede(const double*th,int P,int T,const signed char*K1,const signed char*Q,const signed char*V,const signed char*F,signed char*Y,const double*het,const double*U,int gen){
 double L=0;for(int i=0;i<P;i++){const double*h=het+6*i;double b=th[0],e=th[1],f=exp(-th[2]),br=th[3],ga=th[4],dm=th[5],w=th[6],ep=th[7];int tp=(int)th[8],po=(int)th[9];
  if(gen){b+=h[0];e*=exp(h[1]);br+=h[2];ga+=h[3];w*=exp(h[4]);ep*=exp(h[5]);}double H=0,G=0;
  for(int t=0;t<T;t++){int k=i*T+t;double x;if(K1[k]==0)x=b+H;else if(K1[k]==1)x=br+G;else{double g=lo(ga+(po?G:0));x=b+(tp==0?0:tp==1?g*H:Q[k]==1?-g*H:Q[k]==2?g*(H+dm):g*H);}
   double p=lo(x);if(gen)Y[k]=U[k]<p;L+=log((Y[k]?p:1-p)+1e-300);H*=f;G*=f;if(Y[k]){if(K1[k]==0)H+=e*V[k];if(K1[k]==1)G+=w+ep*F[k];}}}return L;}
/* regra. th: b e d u w ek et. K1 regra presente; V resultado +-1; F aprovacao */
double regra(const double*th,int P,int T,const signed char*K1,const signed char*Q,const signed char*V,const signed char*F,signed char*Y,const double*het,const double*U,int gen){
 double L=0;for(int i=0;i<P;i++){const double*h=het+6*i;double b=th[0],e=th[1],f=exp(-th[2]),u=th[3],w=th[4],ek=th[5],et=th[6];
  if(gen){b+=h[0];e*=exp(h[1]);u*=exp(h[2]);w*=exp(h[3]);ek*=exp(h[4]);et*=exp(h[5]);}double H=0,G=0;
  for(int t=0;t<T;t++){int k=i*T+t;double p=lo(b+H+(K1[k]?u+G:0));if(gen)Y[k]=U[k]<p;L+=log((Y[k]?p:1-p)+1e-300);H*=f;G*=f;if(Y[k]){H+=e*V[k];if(K1[k])G+=w+ek*F[k]+et*V[k];}}}return L;}
