#include <math.h>
#include <string.h>
static double lo(double x){return 1/(1+exp(-x));}
/* Artigo 5, versao 2, Estudo B: soma estavel, sem estouro. th: b I e d be sdb. c evento, V funciona +-1, D sofrimento observado */
static const double X7[7]={-3.750439717725742,-2.366759410734541,-1.154405394739968,0,1.154405394739968,2.366759410734541,3.750439717725742},W7[7]={0.000548268855972,0.030757123967586,0.240123178605013,0.457142857142857,0.240123178605013,0.030757123967586,0.000548268855972};
double perfil(const double*th,int P,int T,const signed char*C,const signed char*V,const double*D,signed char*Y,const double*het,const double*U,int gen){
 double L=0;for(int i=0;i<P;i++){double b=th[0],I=th[1],e=th[2],f=exp(-th[3]),be=th[4];if(gen){b+=het[4*i];I+=het[4*i+1]*(I!=0);e*=exp(het[4*i+2]);be*=exp(het[4*i+3]);}
  double H=0,l[7]={0};for(int t=0;t<T;t++){int k=i*T+t;double x=b-I*C[k]-be*D[k]+H;if(gen)Y[k]=U[k]<lo(x);else for(int j=0;j<7;j++){double z=x+th[5]*X7[j];{double v=Y[k]?-z:z;l[j]-=v>0?v+log1p(exp(-v)):log1p(exp(v));}}H*=f;if(Y[k])H+=e*V[k];}
  if(!gen){double m=l[0],s=0;for(int j=1;j<7;j++)if(l[j]>m)m=l[j];for(int j=0;j<7;j++)s+=W7[j]*exp(l[j]-m);L+=m+log(s);}}return L;}
