"""Independent references, not sharing candidate's algorithms."""
import numpy as np,itertools,cmath,math
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator,CubicSpline

def vdp(mu,x0,y0,T,t):
    sol=solve_ivp(lambda t,z:[z[1],mu*(1-z[0]**2)*z[1]-z[0]],(0,T),[x0,y0],method='DOP853',rtol=2.5e-13,atol=2e-14,dense_output=True)
    assert sol.success
    return sol.sol(np.array(t)).T

def interp(x,y,t,boundary='not-a-knot'):
    return CubicSpline(x,y,bc_type=boundary)(t),PchipInterpolator(x,y)(t)

def clique(n,edges):
    S={tuple(sorted(e)) for e in edges}
    for m in range(n,0,-1):
        best=[c for c in itertools.combinations(range(n),m) if all(e in S for e in itertools.combinations(c,2))]
        if best:return best
    return [()]

def sinmap(z,scale):
    return scale*cmath.sin(z)
