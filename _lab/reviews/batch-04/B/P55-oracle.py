"""Independent NumPy projection + recursive RDP and independent analytic samples."""
import json,math,numpy as np
from pathlib import Path

def samples(kind,seed,dist,n):
 s=seed
 def rand():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s/2**32
 a=8+rand()*12;b=2+rand()*4;phase=rand()*2*math.pi;f=1+int(rand()*3);t=np.arange(n)/(n-1)
 if dist=='cluster':t=t*t
 if kind=='wave':return np.c_[100*t,50+a*np.sin(2*np.pi*f*t+phase)+b*np.sin(14*np.pi*t+phase*.7)]
 return np.c_[50+(25+b*np.sin(6*np.pi*t+phase))*np.cos(2*np.pi*t*f),50+(22+a*.4*np.cos(8*np.pi*t+phase))*np.sin(2*np.pi*t*f)]

def distances(points,a,b):
 diff=b-a;den=np.sum(diff**2,axis=1);rel=points[:,None,:]-a[None,:,:];p=np.divide(np.sum(rel*diff[None,:,:],axis=2),den[None,:],where=den[None,:]!=0,out=np.zeros((len(points),len(a))));return np.linalg.norm(rel-np.clip(p,0,1)[:,:,None]*diff[None,:,:],axis=2)
def rdp(points,e):
 if len(points)<=2:return points
 d=distances(points[1:-1],points[:1],points[-1:]).ravel();i=int(np.argmax(d))+1
 if d[i-1]<=e:return points[[0,-1]]
 return np.concatenate([rdp(points[:i+1],e)[:-1],rdp(points[i:],e)])
def radial(points,e):
 good=[points[0]]
 for p in points[1:-1]:
  if np.linalg.norm(p-good[-1])>e:good.append(p)
 return np.array(good+[points[-1]])
def errors(points,line):
 d=np.min(distances(points,line[:-1],line[1:]),axis=1);return float(np.max(d)),float(np.sqrt(np.mean(d*d)))
rows=json.loads(Path('evidence/experiment.json').read_text())['rows'];assert len(rows)==256;worst=0;viol=0;l=0
for r in rows:
 p=samples(r['kind'],r['seed'],r['dist'],101);fine=samples(r['kind'],r['seed'],'uniform',401);a=rdp(p,r['e']);b=radial(p,r['e']);assert len(a)==r['rdp'] and len(b)==r['radial'],r
 expected=[errors(p,a)[0],errors(p,b)[0],*errors(fine,a),*errors(fine,b)];target=[r['rdpSample'],r['radialSample'],r['rdpFine'],r['rdpRMS'],r['radialFine'],r['radialRMS']];err=max(abs(x-y)for x,y in zip(expected,target));assert err<1e-8,(r,err);worst=max(worst,err);viol+=expected[2]>r['e']+1e-9;l+=len(a)<len(b)
print('Independent numpy/recursive RDP and radial: all',len(rows),'records exact retained counts, max error',worst,'RDP fewer',l,'fine grid over tol',viol)
