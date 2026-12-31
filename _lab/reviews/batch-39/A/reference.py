import numpy as np,math
from scipy.integrate import quad
from scipy.special import ellipk,ellipe
from fractions import Fraction as F
def loop_field_elliptic(R,r,z):
 # Returns B scaled by μ0 I/(2π), cylindrical components.
 if r==0:return (0, math.pi*R*R/(R*R+z*z)**1.5)
 A=(R+r)**2+z*z;D=(R-r)**2+z*z;k=4*R*r/A;K=ellipk(k);E=ellipe(k)
 return z/(r*math.sqrt(A))*(-K+(R*R+r*r+z*z)/D*E), (K+(R*R-r*r-z*z)/D*E)/math.sqrt(A)
def dist_segment(p,a,b):
 p,a,b=map(np.asarray,(p,a,b));v=b-a
 t=np.clip((p-a)@v/(v@v),0,1) if v@v else 0
 return np.linalg.norm(p-a-t*v)
def ford(p,q):return F(p,q),F(1,2*q*q)
