import gzip,json,hashlib,csv,numpy as np
from pathlib import Path
rows=[]
for x in json.load(open('evidence/raw-ledger.json')):
 b=Path('evidence')/x['file']; data=gzip.decompress(b.read_bytes())
 assert len(data)==x['uncompressedBytes'] and hashlib.sha256(data).hexdigest()==x['uncompressedSHA256'] and b.stat().st_size==x['compressedBytes']
 rows+=json.loads(data)
cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==30
maxerr=0
for r,c in zip(rows,cs):
 p=np.array(r['p'],float);u,v,w,z=p
 co=[u,3*(v-u),3*(w-2*v+u),z-3*w+3*v-u]
 def bez(t):
  t=np.asarray(t)[...,None];return ((co[3]*t+co[2])*t+co[1])*t+co[0]
 def deriv(t):return (3*co[3]*t+2*co[2])*t+co[1]
 def dist(p,a,b):
  d=b-a;norm=np.sum(d*d,axis=-1);q=np.divide(np.sum((p-a)*d,axis=-1),norm,out=np.zeros_like(norm,dtype=float),where=norm>0)
  return np.linalg.norm(p-a-np.clip(q,0,1)[...,None]*d,axis=-1)
 samples=np.array(r['samples']);t=samples[:,0];q=bez(t)
 assert np.max(abs(q-samples[:,1:3]))<1e-11 and len(t)==2049
 assert np.array_equal(t,np.linspace(0,1,2049))
 nseg=len(r['adaptive'])-1;assert len(r['fixed'])==nseg+1
 for mode,k in [('adaptive',3),('fixed',4)]:
  ts=np.array([x['t'] for x in r[mode]]);pts=np.array([x['p'] for x in r[mode]])
  assert np.allclose(pts,bez(ts),atol=1e-11,rtol=0) and ts[0]==0 and ts[-1]==1 and np.all(np.diff(ts)>0)
  ix=np.clip(np.searchsorted(ts,t,side='left')-1,0,len(ts)-2)
  e=dist(q,pts[ix],pts[ix+1]);maxerr=max(maxerr,np.max(abs(e-samples[:,k])))
  assert np.max(abs(e-samples[:,k]))<1e-11
  suffix=mode.capitalize()
  assert abs(np.max(e)-r['max'+suffix])<1e-11 and abs(np.sqrt(np.mean(e*e))-r['rms'+suffix])<1e-11
  if mode=='adaptive':
   # interval endpoint derivatives produce exact restricted cubic inner control points
   d=np.diff(ts)
   ca=np.array([deriv(x) for x in ts[:-1]])*d[:,None]/3+pts[:-1]
   cb=pts[1:]-np.array([deriv(x) for x in ts[1:]])*d[:,None]/3
   bounds=np.maximum(dist(ca,pts[:-1],pts[1:]),dist(cb,pts[:-1],pts[1:]))
   assert abs(max(bounds)-r['bound'])<1e-11 and sum(bounds>r['eps']+1e-10)==r['capped']
   assert np.max(e)<=r['bound']+1e-11
 assert int(c['id'])==r['id'] and int(c['segments'])==nseg
print('PASS all 30 configurations 61470 points independently Horner/derivative restricted polynomial and vector projection; maximum distance diff',maxerr)
