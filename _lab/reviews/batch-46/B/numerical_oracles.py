import numpy as np,cmath,math
def harmonic_fd(nodes,L,alpha,period,left=1+0j,right=0+0j):
 """Harmonic temperature, Dirichlet ends, centered difference solved with dense pivoting."""
 dx=L/(nodes-1);omega=2*math.pi/period
 a=np.eye(nodes,dtype=complex)*(-2j*0-2-alpha**-1*1j*omega*dx*dx)
 a+=np.eye(nodes,k=1)+np.eye(nodes,k=-1)
 a[0,:]=0;a[0,0]=1;a[-1,:]=0;a[-1,-1]=1
 rhs=np.zeros(nodes,complex);rhs[0]=left;rhs[-1]=right
 return np.linalg.solve(a,rhs)
def harmonic_analytic(xs,L,alpha,period,left=1+0j,right=0+0j):
 q=cmath.sqrt(2j*math.pi/(alpha*period));return np.array([(left*cmath.sinh(q*(L-x))+right*cmath.sinh(q*x))/cmath.sinh(q*L) for x in xs])
def gaussian_blob_response(scale,sigma,k=1.1):
 """Continuous 2-D Gaussian unit height blob. At center, normalized negative LoG and DoG/log k."""
 blur=lambda s: sigma**2/(sigma*sigma+s*s)
 log=-2*scale**2*sigma*sigma/(sigma*sigma+scale**2)**2
 dog=(blur(scale*k)-blur(scale))/math.log(k)
 return log,dog
