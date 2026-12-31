import numpy as np
def intersection(l,m):
 # Each line represented ax+by=c, solve independently.
 a,b,c=l;d,e,f=m
 return np.linalg.solve(np.array([[a,b],[d,e]]),np.array([c,f]))
def circle(A,B,C):
 O=np.linalg.solve(2*np.stack([B-A,C-A]),np.array([np.dot(B,B)-np.dot(A,A),np.dot(C,C)-np.dot(A,A)]))
 return O,np.linalg.norm(O-A)
def other(O,R,P,S,T):
 # circles share T; line through both intersections is perpendicular to center vector.
 V=O-P;U=np.array([-V[1],V[0]])/np.linalg.norm(V)
 return T+2*np.dot(P-T,U)*U
