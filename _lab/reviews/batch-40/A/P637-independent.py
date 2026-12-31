from common import *
import gzip,math,itertools,statistics
from collections import Counter
MOD=2**32
def mix(t):
 t=(t^(t>>16))*0x7feb352d%MOD;t=(t^(t>>15))*0x846ca68b%MOD
 return t^(t>>16)
def h(i,j,w,seed):
 r=mix(seed^((j+1)*0x9e3779b9%MOD));q=mix(r^((i+1)*0x85ebca6b%MOD));v=mix(r^((i+1)*0xc2b2ae35%MOD)^0xa5a5a5a5)
 return q%w,(1 if v%2 else -1)
def ref(a,w,d,seed):
 f=[0]*32
 for i,v in a:f[i]+=v
 maps=[[h(i,j,w,seed) for i in range(32)] for j in range(d)];B=[[0]*w for _ in range(d)]
 for j in range(d):
  for b in range(w):B[j][b]=sum(f[i]*s for i,(q,s) in enumerate(maps[j]) if q==b)
 rows=[[B[j][maps[j][i][0]]*maps[j][i][1] for j in range(d)] for i in range(32)]
 est=[int(statistics.median(q)) for q in rows];err=[a-b for a,b in zip(est,f)];active=[i for i,v in enumerate(f) if v]
 collisions=sum(maps[j][i][0]==maps[j][k][0] for j in range(d) for i,k in itertools.combinations(active,2))
 return dict(buckets=B,exact=f,rowEst=rows,est=est,err=err,active=active,collisions=collisions,updates=len(a)*d,maxErr=max(map(abs,err)),mae=sum(map(abs,err))/32,exactQueries=err.count(0))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='7888a8e4bb0c2fedbdf910a9f9af59802bf69608f29e7cdf896663e7ba05b61c';blob=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];raw=json.loads(blob);assert len(raw)==216
 for r in raw:assert ref(r['a'],r['width'],r['d'],r['seed'])=={k:r[k] for k in ref(r['a'],r['width'],r['d'],r['seed'])}
 rng=random.Random(637);cases=[[[],2,7,4294967295],[[[0,20],[0,-20],[31,-20]],32,7,0]]
 for _ in range(60):
  a=[[rng.randrange(32),rng.randint(-20,20)] for _ in range(rng.randrange(201))];cases.append([a,rng.randrange(2,33),rng.choice([1,3,5,7]),rng.randrange(MOD)])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.solve(...x))))')
 for args,r in zip(cases,got):assert ref(*args)==r
 print('PASS 216 archive +62 random/edge signed streams, independent Python uint32 hash and final-net bucket reconstruction, full rows/median/miss/collision/metrics',sum(len(r['a']) for r in raw)+sum(len(x[0]) for x in cases),'updates')
