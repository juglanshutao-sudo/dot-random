import numpy as np
def calc(A,B,C):
 A,B,C=map(np.asarray,(A,B,C));P=np.stack([A,B,C])
 a,b,c=np.linalg.norm(P[[1,2,0]]-P[[2,0,1]],axis=1)
 area=abs(np.linalg.det(np.stack((B-A,C-A))))/2
 O=np.linalg.solve(2*np.stack([B-A,C-A]),np.array([np.dot(B,B)-np.dot(A,A),np.dot(C,C)-np.dot(A,A)]))
 R=np.linalg.norm(A-O)
 # independent center via three midpoints, not orthocenter relation.
 X,Y,Z=(P+P[[1,2,0]])/2
 N=np.linalg.solve(2*np.stack([Y-X,Z-X]),np.array([np.dot(Y,Y)-np.dot(X,X),np.dot(Z,Z)-np.dot(X,X)]))
 I=[];r=[]
 for weights in [[a,b,c],[-a,b,c],[a,-b,c],[a,b,-c]]:
  w=np.asarray(weights);I.append((w@P)/w.sum());r.append(2*area/abs(w.sum()))
 return O,R,N,I,r
