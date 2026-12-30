from pathlib import Path
import sys,json,math,subprocess
import numpy as np
p=Path(sys.argv[1]).resolve()
def samples(kind,seed,d,n):
 s=seed
 def rnd():
  nonlocal s
  s=(1664525*s+1013904223)&0xffffffff
  return s/2**32
 a=8+rnd()*12;b=2+rnd()*4;phase=rnd()*2*math.pi;f=1+int(rnd()*3)
 t=np.arange(n,dtype=float)/(n-1)
 if d=='cluster':t=t*t
 if kind=='wave':return np.column_stack([t*100,50+a*np.sin(2*np.pi*f*t+phase)+b*np.sin(14*np.pi*t+phase*.7)])
 return np.column_stack([50+(25+b*np.sin(6*np.pi*t+phase))*np.cos(2*np.pi*f*t),50+(22+a*.4*np.cos(8*np.pi*t+phase))*np.sin(2*np.pi*t*f)])
def distances(points,a,b):
 d=b-a;den=np.sum(d*d,axis=-1)
 dot=np.sum((points-a)*d,axis=-1)
 u=np.divide(dot,den,out=np.zeros_like(dot,dtype=float),where=den!=0).clip(0,1)
 return np.linalg.norm(points-a-u[...,None]*d,axis=-1)
def rdp(p,tol):
 def f(l,r):
  if r-l<2:return [l,r]
  err=distances(p[l+1:r],p[l],p[r]);i=int(err.argmax())+l+1
  if err[i-l-1]<=tol:return [l,r]
  return f(l,i)[:-1]+f(i,r)
 return p[f(0,len(p)-1)]
def radial(p,tol):
 out=[p[0]]
 for x in p[1:-1]:
  if np.linalg.norm(x-out[-1])>tol:out.append(x)
 return np.array(out+[p[-1]])
def errors(ref,path):
 # directed sample-to-polyline, minimum distance across all individual segments.
 d=distances(ref[:,None,:],path[:-1][None,:,:],path[1:][None,:,:]).min(axis=1)
 return d.max(),np.sqrt(np.mean(d*d))
archive=json.loads((p/'evidence/experiment.json').read_text());rows=archive['rows']
worst=0;fine=0;sample=0;more=less=tie=0
for x in rows:
 ref=samples(x['kind'],x['seed'],'uniform',401)
 data=samples(x['kind'],x['seed'],x['dist'],101)
 r=rdp(data,x['e']);d=radial(data,x['e'])
 err=errors(data,r)[0];dr=errors(data,d)[0]
 fineerr,rms=errors(ref,r);fineerr2,rms2=errors(ref,d)
 vals={'rdp':len(r),'radial':len(d),'rdpSample':err,'radialSample':dr,'rdpFine':fineerr,'radialFine':fineerr2,'rdpRMS':rms,'radialRMS':rms2}
 for k,v in vals.items():
  error=abs(v-x[k]);worst=max(error,worst)
  assert error<1e-9,(x,k,v,error)
 assert np.allclose(r[[0,-1]],data[[0,-1]]) and np.allclose(d[[0,-1]],data[[0,-1]])
 fine+=fineerr>x['e']+1e-9;sample+=max(err,dr)>x['e']+1e-9;more+=len(r)>len(d);less+=len(r)<len(d);tie+=len(r)==len(d)
assert len(rows)==256 and fine==41 and sample==0 and less==256 and more==tie==0
# Independent geometry cases on published APIs: a loop with same endpoints, repeated vertices, negative coordinates.
cases=[([[0,0],[0,0],[1,1],[0,0]],.1),([[0,0],[1,0],[2,0]],0),([[-2,-3],[-2,-3],[-2,-3]],0),([[0,0],[3,0],[1,0]],.9)]
rng=np.random.default_rng(245)
for i in range(80):cases.append((rng.integers(-20,21,size=(20,2)).astype(float).tolist(),float(rng.random()*10)))
js="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([p,e])=>[M.rdp(p,e),M.radial(p,e)])));"
res=json.loads(subprocess.check_output(['node','-e',js,str(p/'core.js')],input=json.dumps(cases),text=True))
for (p,e),(a,b) in zip(cases,res):
 # Floating equal-distance ties can differ: assess independently recomputed error and retention order.
 pp=np.array(p)
 for x in [a,b]:assert np.array_equal(np.array(x)[[0,-1]],pp[[0,-1]]) and errors(pp,np.array(x))[0]<=e+1e-9
 assert len(a)==len(rdp(pp,e)) and np.array_equal(b,radial(pp,e))
print('Independent NumPy vectorized segment geometry and recursive split:',len(rows),'archive pairs, maximum discrepancy',worst,'; retained points fewer 256/256, sample violations0, fine-grid41; 84 independent degenerate/random cases passed')
