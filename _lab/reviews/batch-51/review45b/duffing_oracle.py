import numpy as np
from scipy.integrate import solve_ivp
def duffing(a,b,d,x0,v0,ts):
 def rhs(t,y):
  x,v=y;return [v,-d*v-a*x-b*x**3]
 s=solve_ivp(rhs,(ts[0],ts[-1]),(x0,v0),t_eval=ts,method='DOP853',rtol=1e-11,atol=1e-13)
 x,v=s.y;E=.5*v*v+.5*a*x*x+.25*b*x**4
 return x,v,E
