import sys,json,gzip,hashlib,csv,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]).resolve()
def curve(P,t):
 t=np.asarray(t);P=np.asarray(P)
 u=1-t;return np.stack([u**3,3*u*u*t,3*u*t*t,t**3],axis=-1)@P
def deriv(P,t):
 u=1-t;P=np.array(P);return 3*np.array([u*u,2*u*t,t*t])@np.diff(P,axis=0)
def dist(x,a,b):
 edge=b-a;x=np.asarray(x);delta=x-a;d=np.sum(edge*edge,axis=-1)
 proj=np.divide(np.sum(delta*edge,axis=-1),d,out=np.zeros_like(d,dtype=float),where=d!=0)
 return np.linalg.norm(delta-np.clip(proj,0,1)[...,None]*edge,axis=-1)
def adaptive(P,eps):
 # Compute exact same restricted cubic control polygon using endpoint tangent identity,
 # rather than reusing repeated midpoint de Casteljau.
 out=[0.];bounds=[];capped=0
 def rec(a,b,depth):
  nonlocal capped
  A,B=curve(P,a),curve(P,b);C=A+(b-a)/3*deriv(P,a);D=B-(b-a)/3*deriv(P,b)
  flat=float(max(dist(C,A,B),dist(D,A,B)))
  if flat<=eps+1e-13 or depth>=14:
   bounds.append(flat);out.append(b);capped+=flat>eps+1e-13
  else:
   mid=(a+b)/2;rec(a,mid,depth+1);rec(mid,b,depth+1)
 rec(0.,1.,0);return out,max(bounds),capped
def check(P,eps,actual):
 ts,b,k=adaptive(P,eps);got=actual['points'] if 'points' in actual else actual['adaptive'];assert np.max(abs(np.array(ts)-np.array([q['t'] for q in got])))<1e-14
 pts=np.array([q['p'] for q in got]);assert np.max(abs(pts-curve(P,ts)))<1e-11
 assert abs(b-actual['bound'])<1e-11 and k==actual['capped']
 return ts,pts
archive=[]
for l in json.loads((p/'evidence/raw-ledger.json').read_text()):
 z=(p/'evidence'/l['file']).read_bytes();raw=gzip.decompress(z);assert len(z)==l['compressedBytes'] and len(raw)==l['uncompressedBytes'] and hashlib.sha256(raw).hexdigest()==l['uncompressedSHA256'];archive+=json.loads(raw)
assert len(archive)==30;rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==30
mx=0.
for r,c in zip(archive,rows):
 P=r['p'];eps=r['eps'];ts,pts=check(P,eps,r);sample=np.array(r['samples']);t=sample[:,0];truth=curve(P,t);assert len(t)==2049 and np.max(abs(truth-sample[:,1:3]))<1e-11
 f=np.array([q['p'] for q in r['fixed']]);t2=np.array([q['t'] for q in r['fixed']]);assert len(f)==len(pts) and np.max(abs(f-curve(P,t2)))<1e-11 and np.max(abs(t2-np.linspace(0,1,len(f))))<1e-14
 for tag,tt,pp,idx in [('Adaptive',np.array(ts),pts,3),('Fixed',t2,f,4)]:
  ix=np.clip(np.searchsorted(tt,t,side='left')-1,0,len(tt)-2);e=dist(truth,pp[ix],pp[ix+1]);delta=np.max(abs(e-sample[:,idx]));mx=max(mx,delta);assert delta<1e-10 and abs(np.max(e)-r['max'+tag])<1e-10 and abs(np.sqrt(np.mean(e*e))-r['rms'+tag])<1e-10
  if tag=='Adaptive':assert max(e)<=r['bound']+1e-10
  assert float(c['max'+tag])==r['max'+tag] and float(c['rms'+tag])==r['rms'+tag]
 assert float(c['tolerance'])==eps and int(c['segments'])==len(ts)-1 and float(c['certifiedBound'])==r['bound'] and int(c['cappedLeaves'])==r['capped']
# Additional bounded cases with distinct degenerate/near-antipodal control polygons.
cases=[[P,e] for P in [[[0,0],[100,100],[0,100],[100,0]],[[0,0],[100,0],[0,0],[0,0]],[[1,1]]*4,[[0,0],[0,100],[100,0],[100,100]]] for e in [.01,10,1]]+[[[[0,0],[100,100],[0,100],[100,0]],1e-15]]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.adaptive(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (P,e),a in zip(cases,out):check(P,e,a)
print('30 archived x2049 +',len(cases),'extra curves; independent endpoint-tangent subdivision, chord distances matched max delta',mx,'all gzip ledger hashes & CSV exact')
