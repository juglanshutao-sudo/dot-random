import math,itertools,numpy as np
def thermal_exact(x,depth,L=None):
 k=(1+1j)/depth
 return np.exp(-k*np.array(x)) if L==None else np.sinh(k*(L-np.array(x)))/np.sinh(k*L)
def thermal_fd(length,count,depth):
 x=np.linspace(0,length,count+1)
 k=(1+1j)/depth
 h=x[1]-x[0]
 A=(2+h*h*k*k)*np.eye(count-1,dtype=complex)
 A-=np.eye(count-1,k=1)+np.eye(count-1,k=-1)
 b=np.zeros(count-1,complex);b[0]=1
 return x,np.concatenate(([1],np.linalg.solve(A,b),[0]))
def canal_legal(n,clues,dark):
 # clues are dict of (r,c): visible count; dark is set of row/column tuples
 cells=set(itertools.product(range(n),repeat=2))
 if not dark or set(clues)&dark:return False
 if any({(r,c),(r+1,c),(r,c+1),(r+1,c+1)}<=dark for r in range(n-1) for c in range(n-1)):return False
 seen={next(iter(dark))}
 while True:
  new=seen|{b for b in dark if any(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a in seen)}
  if new==seen:break
  seen=new
 if seen!=dark:return False
 for (r,c),v in clues.items():
  count=0
  for dr,dc in [(0,1),(1,0),(0,-1),(-1,0)]:
   x,y=r+dr,c+dc
   while (x,y) in dark:count+=1;x+=dr;y+=dc
  if count!=v:return False
 return True
def project_to_line(P,A,B):
 P,A,B=np.asarray(P),np.asarray(A),np.asarray(B)
 d=B-A
 normal=np.array([-d[1],d[0]])/np.linalg.norm(d)
 return P-normal*np.dot(P-A,normal)
def circumcenter(P):
 A,B,C=np.asarray(P)
 return np.linalg.solve(np.array([B-A,C-A]),np.array([B@B-A@A,C@C-A@A])/2)
