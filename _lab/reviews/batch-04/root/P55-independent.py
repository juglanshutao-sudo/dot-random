from pathlib import Path
import json,sys,math,numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(rows)==256
maxerr=0;counts={'less':0,'more':0,'equal':0,'fineViolation':0}
for r in rows:
 s=r['seed'];vals=[]
 for i in range(4):s=(1664525*s+1013904223)%2**32;vals.append(s/2**32)
 a,b=8+vals[0]*12,2+vals[1]*4;phase=vals[2]*2*math.pi;freq=1+int(vals[3]*3)
 def curve(t):
  if r['kind']=='wave':return np.array([t*100,50+a*np.sin(2*np.pi*freq*t+phase)+b*np.sin(14*np.pi*t+phase*.7)]).T
  return np.array([50+(25+b*np.sin(6*np.pi*t+phase))*np.cos(2*np.pi*t*freq),50+(22+a*.4*np.cos(8*np.pi*t+phase))*np.sin(2*np.pi*t*freq)]).T
 t=np.linspace(0,1,101);x=curve(t*t if r['dist']=='cluster' else t);ref=curve(np.linspace(0,1,401));e=r['e']
 def sd(points,u,v):
  z=v-u;d=z@z
  if not d:return np.linalg.norm(points-u,axis=1)
  f=np.clip((points-u)@z/d,0,1);return np.linalg.norm(points-u-f[:,None]*z,axis=1)
 def rec(i,j):
  if j<=i+1:return [i,j]
  dist=sd(x[i+1:j],x[i],x[j]);k=int(np.argmax(dist))+i+1
  return rec(i,k)[:-1]+rec(k,j) if max(dist)>e else [i,j]
 rdp=x[rec(0,len(x)-1)];keys=[0]
 for i in range(1,len(x)-1):
  if np.linalg.norm(x[i]-x[keys[-1]])>e:keys.append(i)
 keys.append(len(x)-1);rad=x[keys];assert len(rdp)==r['rdp'] and len(rad)==r['radial'];counts['less' if len(rdp)<len(rad) else 'more' if len(rdp)>len(rad) else 'equal']+=1
 def measure(ref,path):
  d=np.min([sd(ref,u,v) for u,v in zip(path,path[1:])],axis=0);return float(max(d)),float(np.sqrt(np.mean(d*d)))
 for prefix,path in [('rdp',rdp),('radial',rad)]:
  sample,_=measure(x,path);fine,rms=measure(ref,path)
  for key,val in [(prefix+'Sample',sample),(prefix+'Fine',fine),(prefix+'RMS',rms)]:
   d=abs(val-r[key]);maxerr=max(maxerr,d);assert d<1e-9,(r,key,d)
  assert sample<=e+1e-9
  if prefix=='rdp' and fine>e+1e-9:counts['fineViolation']+=1
print('Independent recursive segmented geometry and 401-point measurement: all',len(rows),'rows match, max delta',maxerr,counts)
