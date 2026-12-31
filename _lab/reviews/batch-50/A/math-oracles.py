import numpy as np
def null(A):return np.linalg.svd(np.asarray(A),full_matrices=True)[2][-1]
def projective_dist(a,b):
 a=np.asarray(a,dtype=float);b=np.asarray(b,dtype=float)
 a/=np.linalg.norm(a);b/=np.linalg.norm(b)
 return min(np.linalg.norm(a-b),np.linalg.norm(a+b))
def heat_periodic(initial,t,alpha,Lx=2*np.pi,Ly=2*np.pi):
 U=np.asarray(initial);ny,nx=U.shape;kx=2*np.pi*np.fft.fftfreq(nx,Lx/nx);ky=2*np.pi*np.fft.fftfreq(ny,Ly/ny)
 return np.fft.ifft2(np.fft.fft2(U)*np.exp(-alpha*t*(ky[:,None]**2+kx[None,:]**2))).real
