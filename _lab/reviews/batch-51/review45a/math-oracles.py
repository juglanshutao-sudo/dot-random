import numpy as np,math
from scipy.integrate import solve_ivp,quad
def duffing(a,b,d,x0,v0,t):
 def rhs(t,z):
  x,v=z;return [v,-d*v-a*x-b*x**3]
 return solve_ivp(rhs,[0,max(t,1e-12)],[x0,v0],rtol=2e-12,atol=1e-13,dense_output=True,method='DOP853')
def energy(a,b,x,v):return .5*v*v+.5*a*x*x+.25*b*x**4
def napoleon(P,external=True):
 p=np.asarray(P,dtype=float);area=np.linalg.det(np.stack([p[1]-p[0],p[2]-p[0]]));s=(-1 if area>0 else 1)*(1 if external else -1)
 points=[]
 for i in range(3):
  A,B=p[i],p[(i+1)%3];v=B-A;N=np.array([-v[1],v[0]])*s
  points.append((A+B)/2+math.sqrt(3)*N/6)
 return np.array(points)
