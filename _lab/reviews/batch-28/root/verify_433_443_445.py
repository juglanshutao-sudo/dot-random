from pathlib import Path
import sys,hashlib,os,math,json,gzip,csv,io
from collections import Counter
from scipy.special import ellipe
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def path(n):return next(root.glob('p'+str(n)+'-*'))
def sha(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=path(433);data=json.loads((p/'evidence/experiment.json').read_text())['data']
delta=0;maxes=[0]*4
for d in data:
 q=d['q'];r=4*ellipe(1-q*q);ref=d['ref']
 delta=max(delta,abs(ref-r)/r)
 assert abs(ref-r)<1e-12
 h=((1-q)/(1+q))**2;n=64
 # independent formulas, integrate with adaptive quadrature for reference,
 # and vector-free direct polygon distances.
 exact=4*quad(lambda t:math.sqrt(q*q+(1-q*q)*math.sin(t)**2),0,math.pi/2,epsabs=1e-12,epsrel=1e-12)[0]
 assert abs(exact-r)<1e-11
 vals=[math.pi*(3*(1+q)-math.sqrt((1+3*q)*(3+q))),math.pi*(1+q)*(1+3*h/(10+math.sqrt(4-3*h))),4*math.pi/(6*n)*sum((1 if k in (0,n) else 2 if k%2==0 else 4)*math.sqrt(q*q+(1-q*q)*math.sin(k*math.pi/(2*n))**2) for k in range(n+1)),sum(math.dist((math.cos(2*math.pi*k/(4*n)),q*math.sin(2*math.pi*k/(4*n))),(math.cos(2*math.pi*(k+1)/(4*n)),q*math.sin(2*math.pi*(k+1)/(4*n)))) for k in range(4*n))]
 for i,v in enumerate(vals):
  e=(v-r)/r;assert abs(e-d['rel'][i])<2e-12;maxes[i]=max(maxes[i],abs(e))
print('P433',len(data),'independent ellipe + quad; max reference relative error',delta,'method maxima',maxes,'SHA',sha(p),flush=True)
p=path(443);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip();d=json.loads(raw)['samples'];c=Counter()
for x in d:
 a=x['table'];s=x['csv'];j=x['json']
 assert list(csv.reader(io.StringIO(s,newline=''),strict=True))==json.loads(j)==a
 # Explicit size formula, independent quote and escape count.
 expected=sum(sum(len(v.encode())+(2+v.count('"') if not v or any(k in v for k in ',\r\n"') else 0) for v in row)+len(row)-1+2 for row in a)
 assert len(s.encode())==expected==x['csvBytes']
 assert len(json.dumps(a,ensure_ascii=False,separators=(',',':')).encode())==len(j.encode())==x['jsonBytes']
 c['smaller' if x['csvBytes']<x['jsonBytes'] else 'tie' if x['csvBytes']==x['jsonBytes'] else 'larger']+=1
print('P443',len(d),'byte formula, strict decoders, gzip checksum verified',dict(c),'SHA',sha(p),flush=True)
p=path(445);d=json.loads((p/'evidence/experiment.json').read_text());small=0
for x in d:
 weights=x['weights'];t=x['t'];reachable={0}
 for w in weights:reachable|={a+w for a in reachable if a+w<=t}
 mask=sum(1<<i for i in reachable);assert mask==int(x['scalarHex'],16)==int(x['bitsetHex'],16)
 assert x['count']==len(reachable) and x['reachable']==(t in reachable)
 assert x['scalarBytes']==t+1 and x['packedBytes']==(t+8)//8
 assert x['scalarUpdates']==sum(max(0,t-w+1) for w in weights)
 if len(weights)<=12:
  from itertools import combinations
  brute={sum(a) for n in range(len(weights)+1) for a in combinations(weights,n) if sum(a)<=t}
  assert brute==reachable;small+=1
print('P445',len(d),'independent set expansion, small exhaustive combos',small,'SHA',sha(p),flush=True)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for n in (433,443,445):
  for width in (1440,320):
   ctx=b.new_context(viewport={'width':width,'height':900},offline=True);pg=ctx.new_page();err=[];remote=[]
   pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((path(n)/'index.html').resolve().as_uri())
   if n==433:
    pg.fill('#a','3.5');pg.fill('#q','0.0035');pg.fill('#n','128');assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==4
    actual=float(pg.locator('#ref').inner_text());assert abs(actual-14*ellipe(1-.0035**2))<1e-7
    pg.fill('#q','0');pg.click('#solve');assert pg.locator('#rows tr').count()==0
   elif n==443:
    a=[['','带"引号','one\r\ntwo','🌿']]
    pg.fill('#data',json.dumps(a,ensure_ascii=False));assert pg.locator('#out').is_hidden();pg.click('#compare')
    assert pg.locator('#out').is_visible();assert pg.locator('#csvN').inner_text()==str(len('"","带""引号","one\r\ntwo",🌿\r\n'.encode()))+' B'
    pg.fill('#data','[["a"],["b","c"]]');pg.click('#compare');assert pg.locator('#out').is_hidden()
   else:
    pg.fill('#weights','0,3,5,9');pg.fill('#t','8');assert pg.locator('#hex').inner_text()=='';pg.click('#go');assert '目标 8 可达' in pg.locator('#result').inner_text()
    pg.fill('#weights','0,3,9');pg.click('#go');assert '不可达' in pg.locator('#result').inner_text()
    pg.fill('#t','-1');pg.click('#go');assert pg.locator('#hex').inner_text()==''
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(n,width,err,remote)
   print('P'+str(n),width,'native offline additional input, stale, invalid rejection, width PASS',flush=True);ctx.close()
 b.close()
