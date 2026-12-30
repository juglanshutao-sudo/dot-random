#include <math.h>
/* Interior row-major vector, boundaries are absent. Apply splitting A=D-L-U. */
int solve(int n,int gs,int initial,double tol,int cap,double *x,double *res,double *err){
 int m=n-1,s=m*m; double f[s],u[s],z[s],rhs[s];double pi=acos(-1.);
 for(int y=0;y<m;y++)for(int i=0;i<m;i++){int k=y*m+i;u[k]=sin(pi*(i+1)/n)*sin(pi*(y+1)/n);f[k]=2*pi*pi*u[k];x[k]=initial==1?((i+y)%2?-.5:.5):initial==2?.7*u[k]:0;}
 int t=0;
 for(;;){*res=0;*err=0;
 for(int y=0;y<m;y++)for(int i=0;i<m;i++){int k=y*m+i;double a=i?x[k-1]:0,b=i<m-1?x[k+1]:0,c=y?x[k-m]:0,d=y<m-1?x[k+m]:0; double r=f[k]-n*n*(4*x[k]-a-b-c-d);*res=fmax(*res,fabs(r));*err=fmax(*err,fabs(x[k]-u[k]));}
 if(*res<=tol||t==cap)return t;
 for(int y=0;y<m;y++)for(int i=0;i<m;i++){int k=y*m+i;double a=i?x[k-1]:0,b=i<m-1?x[k+1]:0,c=y?x[k-m]:0,d=y<m-1?x[k+m]:0;rhs[k]=f[k]/(n*n)+a+b+c+d;}
 if(gs)for(int y=0;y<m;y++)for(int i=0;i<m;i++){int k=y*m+i;z[k]=(rhs[k]+(i?z[k-1]-x[k-1]:0)+(y?z[k-m]-x[k-m]:0))*.25;}else for(int k=0;k<s;k++)z[k]=rhs[k]*.25;
 for(int k=0;k<s;k++)x[k]=z[k];t++;
 }
}
