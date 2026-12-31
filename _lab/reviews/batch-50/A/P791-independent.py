import sys,hashlib,json,subprocess,gzip,math,random
from pathlib import Path
import numpy as np
from scipy.stats import wasserstein_distance
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
D=json.loads(raw);assert len(D)==32
def field(kind,n,target=False):
 Y,X=np.mgrid[0:n,0:n];t=(X*n+Y+.5)/n**2
 def rnd(x):return np.floor(x+.5).astype(int)
 if target:
  if kind=='uniform':v=np.floor(256*t)
  elif kind=='bright':v=rnd(255*np.sqrt(t))
  elif kind=='twoPeaks':v=rnd(np.where(t<.5,20+120*t,180+120*(t-.5)))
  else:v=np.full_like(t,140)
 else:
  if kind=='ramp':v=rnd(65+65*t)
  elif kind=='ties':v=np.asarray([30,100,165,225])[np.floor(t*4).astype(int)]
  elif kind=='bimodal':v=rnd(np.where(t<.35,20+45*t/.35,180+40*(t-.35)/.65))
  else:v=np.full_like(t,95)
 return v.ravel().astype(int)
def mapping(s,t):
 s=np.array(s);t=np.array(t);L=np.arange(256)
 F=np.count_nonzero(s[:,None]<=L[None,:],axis=0);T=np.count_nonzero(t[:,None]<=L[None,:],axis=0)
 eq=(510*F+len(s))//(2*len(s));ma=np.array([max(int(t.min()),int(np.where(T*len(s)>=r*len(t))[0][0])) for r in F])
 return eq,ma,eq[s],ma[s]
def metrics(s,t):
 h=np.bincount(s,minlength=256)/len(s);g=np.bincount(t,minlength=256)/len(t)
 return dict(tv=sum(abs(h-g))/2,ks=max(abs(np.cumsum(h-g))),w1=wasserstein_distance(s,t)/255,levels=int(np.count_nonzero(h)))
for d in D:
 s=field(d['sourceName'],d['n']);t=field(d['targetName'],d['n'],True);assert np.array_equal(s,d['source']) and np.array_equal(t,d['target'])
 a,b,c,e=mapping(s,t)
 for k,v in [('eqLut',a),('matchLut',b),('equalized',c),('matched',e)]:assert np.array_equal(v,d[k])
 for key,v in [('source',s),('eq',c),('match',e)]:
  m=metrics(v,t)
  assert all(abs(x-d[key+'Metrics'][k])<1e-12 for k,x in m.items())
rng=random.Random(791);fresh=[]
for _ in range(70):
 s=[rng.choice([0,10,80,180,255]) for j in range(rng.randrange(1,70))];t=[rng.randrange(256) for j in range(rng.randrange(1,90))];fresh.append([s,t])
fresh.extend([[[7]*5,[140]*3],[[0,255],[0,1,2]],[[255],[1,2,3]]])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([s,t])=>m.mapLevels(s,t))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(fresh)]))
for (s,t),d in zip(fresh,out):
 for k,v in zip(['eqLut','matchLut','equalized','matched'],mapping(s,t)):assert np.array_equal(v,d[k])
print(len(D),'archive +',len(fresh),'fresh unequal-size/custom distributions; independent direct counting CDF inversion, generated pixels, all LUTs/masks, scipy Wasserstein metric checked')
def counts(k):
 delta=[e['matchMetrics'][k]-e['eqMetrics'][k] for e in D]
 return sum(x<-1e-12 for x in delta),sum(x>1e-12 for x in delta),sum(abs(x)<=1e-12 for x in delta)
assert counts('tv')==(22,0,10) and counts('ks')==(26,2,4) and counts('w1')==(26,2,4)
e=next(e for e in D if e['n']==64 and e['sourceName']=='ties' and e['targetName']=='bright');assert abs(e['matchMetrics']['tv']-.98022)<.0000051 and abs(e['eqMetrics']['tv']-.98438)<.0000051 and e['matchMetrics']['w1']>e['eqMetrics']['w1'] and e['matchMetrics']['ks']>e['eqMetrics']['ks']
print('aggregate 22 lower/10 equal TV and 26/2/4 KS, W1 verified, stated tied-level counterexample')
