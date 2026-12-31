import numpy as np, json,gzip,hashlib,random,subprocess
def ref(a,p):
 a=np.array(a,np.int64);n=len(a);counts=np.bincount(a,minlength=256);cdf=counts.cumsum();mi=cdf[a.min()];lo=np.searchsorted(cdf,(n*p+99)//100);hi=np.searchsorted(cdf,(n*(100-p)+99)//100)
 # Exact positive half-up rounding as integer ratios.
 eq=a.copy() if mi==n else (2*255*(cdf[a]-mi)+(n-mi))//(2*(n-mi))
 st=a.copy() if lo==hi else (2*255*np.clip(a-lo,0,hi-lo)+(hi-lo))//(2*(hi-lo))
 def metrics(v):
  c=np.bincount(v,minlength=256);prob=c[c>0]/n
  return dict(hist=c.tolist(),mean=float(v.mean()),sd=float(v.std()),entropy=float(-(prob*np.log2(prob)).sum()),sat=int(c[0]+c[-1]),range=int(v.max()-v.min()),levels=int(len(prob)))
 return dict(eq=eq.tolist(),st=st.tolist(),lo=int(lo),hi=int(hi),clipped=int(np.sum((a<lo)|(a>hi))) if lo!=hi else 0,metrics=dict(orig=metrics(a),eq=metrics(eq),st=metrics(st)))
def check(a,p,r):
 ex=ref(a,p)
 assert all(r[k]==ex[k]for k in ['eq','st','lo','hi','clipped'])
 for ty,m in ex['metrics'].items():
  for k,v in m.items():
   assert np.isclose(r['metrics'][ty][k],v,atol=1e-10)if isinstance(v,float)else r['metrics'][ty][k]==v
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();rows=json.loads(raw);assert len(rows)==30
 expected=open('evidence/raw-sha256.txt').read().split()[0];assert hashlib.sha256(raw).hexdigest()==expected
 for r in rows:check(r['raw'],r['p'],r)
 rng=random.Random(647);cases=[]
 for _ in range(80):
  a=[rng.randrange(256)for i in range(rng.randrange(1,1200))];cases.append([a,rng.choice([2,5,10])])
 cases += [[[37]*55,2],[[0]*98+[255]*2,5],[[0,1,128,255],10]]
 js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.compare(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (a,p),r in zip(cases,out):check(a,p,r)
 print('PASS 30 archived+83 fresh gray arrays; exact SHA, integer CDF mapping/percentile ranks and half-up rounding independently; every output pixel and histogram metrics')
