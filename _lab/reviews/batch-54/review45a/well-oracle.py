import numpy as np,math
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
def analytic(z0):
 out=[]
 for i in range(100):
  target=(i+1)*math.pi/2
  if target>=z0+math.pi/2:break
  x=brentq(lambda v:v+math.asin(v/z0)-target,0,z0,xtol=1e-14)
  if x>=z0:break
  out.append(x)
 return np.array(out)
def fd(z0,x,edge=1,energy_floor=0):
 h=x[1]-x[0];pot=np.where(abs(x)<edge,energy_floor,z0*z0+energy_floor)
 return eigh_tridiagonal(2/h**2+pot,np.full(len(x)-1,-1/h**2),eigvals_only=True)
