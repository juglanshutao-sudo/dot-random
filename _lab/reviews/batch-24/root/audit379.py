from pathlib import Path
import json,gzip,hashlib,os
from collections import Counter,defaultdict
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p379-*'))
rawpath=p/'evidence/experiment.json'
if rawpath.exists():raw=rawpath.read_bytes()
else:
 raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert any(hashlib.sha256(raw).hexdigest() in f.read_text() for f in (p/'evidence').glob('*.sha256'))
ds=json.loads(raw);assert len(ds)==144
def source(seed,kind):
 s=seed;out=[]
 lists=[['robot','sensor','motor','camera'],['checks','moves','reads','maps'],['机器人','传感器','电机','相机'],['检查','移动','读取','测量']]
 for i in range(24):
  vals=[]
  for a in lists:
   s=(s*1664525+1013904223)%2**32;vals.append(a[s//2**30])
  x,y,z,w=vals
  out.append(f'{x} {y} {x} log {i}' if kind=='en' else f'{z}{w}{z}记录{i}' if kind=='zh' else f'{z} {x} {w} {y} 🙂 {i}')
 return out
def replace(seq,pair,k):
 it=iter(range(len(seq)));out=[]
 for i in it:
  if tuple(seq[i:i+2])==pair:
   out.append(k);next(it,None)
  else:out.append(seq[i])
 return out
def check(r,seed,profile,budget):
 lines=source(seed,profile);assert lines[:16]==r['train'] and lines[16:]==r['heldout'] and len(set(lines))==24
 vals=[list(s.encode()) for s in lines];vocab=[bytes([i]) for i in range(256)];merges=[]
 for k in range(budget):
  freq=Counter(pair for seq in vals[:16] for pair in zip(seq,seq[1:]));best=min(freq,key=lambda x:(-freq[x],x)) if freq else None
  if best is None or freq[best]<2:break
  a,b=best;idx=len(vocab);merges.append([a,b,idx,freq[best]]);vocab.append(vocab[a]+vocab[b]);vals=[replace(s,best,idx) for s in vals]
 assert merges==r['merges'] and vals[:16]==r['trainTokens'] and vals[16:]==r['heldoutTokens']
 assert all(b''.join(vocab[t] for t in seq)==line.encode() for seq,line in zip(vals,lines))
 assert [r[k] for k in ['trainBytes','heldoutBytes','trainCount','heldoutCount','vocabCount','addedPayload']]==[sum(len(x.encode()) for x in lines[:16]),sum(len(x.encode()) for x in lines[16:]),sum(map(len,vals[:16])),sum(map(len,vals[16:])),len(vocab),sum(map(len,vocab[256:]))]
for r in ds:check(r,r['seed'],r['profile'],r['budget'])
print('144 cases all 3456 original sentences, Counter pair counts independent ordered merges+all token IDs/byte reconstruction/count/vocab payload exact')
for kind in ['en','zh','mixed']:
 z=[r for r in ds if r['profile']==kind and r['budget']==48];print(kind,'heldout byte count',sum(r['heldoutBytes'] for r in z),'token count',sum(r['heldoutCount'] for r in z))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  pg=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri());pg.locator('#profile').select_option('mixed');pg.locator('#seed').fill('4294967295');pg.locator('#budget').fill('48');assert pg.locator('#result').is_hidden();pg.locator('#run').click()
  with pg.expect_download() as dl:pg.locator('#download').click()
  r=json.loads(dl.value.path().read_text());check(r,4294967295,'mixed',48);pg.locator('#budget').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not req;pg.close();print(width,'actual offline mixed max seed/budget decoded downloaded IDs, invalid clear PASS')
 b.close()
print('SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
