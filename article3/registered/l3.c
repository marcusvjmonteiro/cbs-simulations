#include <math.h>
double l3(const double*th,int P,int T,const signed char*F,signed char*Y,signed char*O,const double*bi,const double*u1,const double*u2,const double*pp,int gen){
 double b=th[0],ze=th[1],f=exp(-th[2]),v=th[3],L=0;for(int i=0;i<P;i++){double H=0,Z=th[4];for(int t=0;t<T;t++){int k=i*T+t;double p=1/(1+exp(-(b+(gen?bi[i]:0)+H)));
  if(gen){Y[k]=F[k]?0:u1[k]<p;O[k]=u2[k]<(Y[k]?pp[1]:pp[0]);}
  if(!F[k])L+=log((Y[k]?p:1-p)+1e-300);H*=f;if(Y[k])H+=ze*(Z-O[k]);else Z+=v*(O[k]-Z);}}return L;}
