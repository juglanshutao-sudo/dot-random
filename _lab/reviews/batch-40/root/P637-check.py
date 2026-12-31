from pathlib import Path
import sys,json,subprocess,os,hashlib,random,gzip,numpy as np,itertools
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p637-count-sketch'
mask=2**32-1
def mix(x):
 x^=x>>16;x=x*0x7feb352d&mask;x^=x>>15;x=x*0x846ca68b&mask;return x^(x>>16)
def h(i,j,w,s):
 a=mix(s^(((j+1)*0x9e3779b9)&mask));b=mix(a^(((i+1)*0x85ebca6b)&mask));g=mix(a^(((i+1)*0xc2b2ae35)&mask)^0xa5a5a5a5);return b%w,1 if g%2 else -1
def check(a,w,d,seed,r):
 # Independent signed linear measurement matrices; apply to final frequency vector, not each update stream.
 x=np.zeros(32,dtype=np.int64)
 for i,v in a:x[i]+=v
 H=np.zeros((d,w,32),dtype=np.int64);coords=[]
 for j in range(d):
  pairs=[h(i,j,w,seed) for i in range(32)];coords.append(pairs)
  for i,(b,s) in enumerate(pairs):H[j,b,i]=s
 y=H@x;re=np.stack([H[j].T@y[j] for j in range(d)],axis=1);est=np.median(re,axis=1).astype(int);err=est-x
 assert np.array_equal(x,r['exact']) and np.array_equal(y,r['buckets']) and np.array_equal(re,r['rowEst']) and np.array_equal(est,r['est']) and np.array_equal(err,r['err'])
 active=np.flatnonzero(x);collisions=sum(coords[j][i][0]==coords[j][k][0] for j in range(d) for i,k in itertools.combinations(active,2));assert collisions==r['collisions'] and r['updates']==len(a)*d
 assert int(np.max(np.abs(err)))==r['maxErr'] and abs(np.mean(np.abs(err))-r['mae'])<1e-12 and int(np.sum(err==0))==r['exactQueries']
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];data=json.loads(raw)
rng=random.Random(637);cases=[dict(a=[[rng.randrange(32),rng.randrange(-20,21)] for _ in range(rng.randrange(201))],w=rng.randrange(2,33),d=rng.choice([1,3,5,7]),seed=rng.randrange(2**32)) for _ in range(80)]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.solve(c.a,c.w,c.d,c.seed))))"],cwd=p,input=json.dumps(cases),text=True))
for d in data:check(d['a'],d['width'],d['d'],d['seed'],d)
for c,r in zip(cases,out):check(c['a'],c['w'],c['d'],c['seed'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').fill('1 10\n1 -10\n3 -5\n3 5');assert '变更' in t.locator('#result').inner_text();t.locator('#go').click();assert '精确 32/32' in t.locator('#result').inner_text();t.locator('#a').fill('32 1');t.locator('#go').click();assert '标签' in t.locator('#err').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh signed hash measurement matrices, row estimates and collision/cost certificates, actual cancellation UI dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
