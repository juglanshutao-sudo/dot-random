"""Independent batch36 references."""
import math,itertools,numpy as np
from scipy.optimize import minimize

def sagitta(r,R):return r*r/(R+math.sqrt(max(0,R*R-r*r)))
def ring_from_t(t,R):return math.sqrt(t*(2*R-t)),math.sqrt(2*R*t)
def mec(pts):
 # Convex quadratic epigraph optimization, with feasible seed centered at centroid.
 p=np.array(pts,float);c=p.mean(0);rad=np.max(np.sum((p-c)**2,axis=1))
 cons={'type':'ineq','fun':lambda x:x[2]-np.sum((p-x[:2])**2,axis=1),'jac':lambda x:np.column_stack((2*(p-x[:2]),np.ones(len(p))))}
 s=max(1,np.max(np.abs(p)));q=p/s;p0=q.mean(0)
 c0=np.r_[p0,np.max(np.sum((q-p0)**2,axis=1))]
 con={'type':'ineq','fun':lambda x:x[2]-np.sum((q-x[:2])**2,axis=1),'jac':lambda x:np.column_stack((2*(q-x[:2]),np.ones(len(q))))}
 opt=minimize(lambda x:x[2],c0,method='SLSQP',jac=lambda x:np.array([0.,0.,1.]),constraints=con,bounds=[(None,None),(None,None),(0,None)],options={'ftol':1e-13,'maxiter':200})
 assert np.min(con['fun'](opt.x))>-1e-8
 return opt.x[:2]*s,math.sqrt(max(0,opt.x[2]))*s
def tsp(pts):
 p=np.array(pts);d=np.linalg.norm(p[:,None]-p[None,:],axis=2);n=len(p)
 return min(sum(d[a,b] for a,b in zip((0,)+q,q+(0,))) for q in itertools.permutations(range(1,n)))
def ratio(a,b,c,d):return (a-c)*(b-d)/((a-d)*(b-c))
