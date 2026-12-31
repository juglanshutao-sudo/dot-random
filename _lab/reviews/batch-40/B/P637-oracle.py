import gzip,hashlib,json,subprocess,random,statistics
from collections import Counter
MASK=2**32-1
def mix(x):
 x&=MASK;x=((x^(x>>16))*0x7feb352d)&MASK;x=((x^(x>>15))*0x846ca68b)&MASK;return x^(x>>16)
def ref(a,w,d,seed):
 exact=Counter()
 for i,v in a:exact[i]+=v
 f=[exact[i]for i in range(32)];active=[i for i in range(32)if f[i]]
 tables=[];row=[[]for _ in f];collisions=0
 for j in range(d):
  r=mix(seed^((j+1)*0x9e3779b9));h=[mix(r^((i+1)*0x85ebca6b))%w for i in range(32)];s=[2*(mix(r^((i+1)*0xc2b2ae35)^0xa5a5a5a5)&1)-1 for i in range(32)]
  tab=[sum(s[i]*f[i]for i in range(32)if h[i]==b) for b in range(w)];tables.append(tab)
  for i in range(32):row[i].append(s[i]*tab[h[i]])
  k=Counter(h[i]for i in active);collisions+=sum(v*(v-1)//2 for v in k.values())
 est=[statistics.median(x)for x in row];err=[x-y for x,y in zip(est,f)]
 return dict(buckets=tables,exact=f,rowEst=row,est=est,err=err,active=active,collisions=collisions,updates=len(a)*d,maxErr=max(map(abs,err)),mae=sum(map(abs,err))/32,exactQueries=err.count(0))
def verify(r):
 ex=ref(r['a'],r['width'],r['d'],r['seed']);assert all(r[k]==v for k,v in ex.items())
if __name__=='__main__':
 raw=gzip.open("evidence/experiment.json.gz","rb").read();assert hashlib.sha256(raw).hexdigest()==open("evidence/experiment.sha256").read().split()[0];archive=json.loads(raw);assert len(archive)==216
 for r in archive:verify(r)
 rng=random.Random(637);cases=[]
 for _ in range(80):
  a=[[rng.randrange(32),rng.randrange(-20,21)]for i in range(rng.randrange(201))];cases.append([a,rng.randrange(2,33),rng.choice([1,3,5,7]),rng.randrange(2**32)])
 cases += [[[[0,20],[0,-20],[31,-7]],2,7,2**32-1],[[],32,1,0]]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,width,d,seed])=>({a,width,d,seed,...M.solve(a,width,d,seed)}))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for r in out:verify(r)
 print('PASS 216 archived +82 fresh signed vectors via aggregate-first Python unsigned32 hash, dense signed projection, row estimates, collision combinatorics and error metrics')
