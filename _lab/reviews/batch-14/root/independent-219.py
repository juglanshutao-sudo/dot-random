from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,hashlib,math,os,sys
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p219-*'));rows=json.loads((p/'evidence/experiment.json').read_text())
counts=Counter();digits='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
for r in rows:
 b=r['base'];f=abs(F(r['source']));n,d=f.numerator,f.denominator
 assert int(r['n'])==n and int(r['d'])==d
 seq=r['seq'];whole=int(r['whole'],b)
 assert whole==n//d
 if r['kind']=='finite':
  v=F(whole)+F(int(seq or '0',b),b**len(seq));assert v==f
 elif r['kind']=='repeating':
  i=r['repeatAt'];a=seq[:i];c=seq[i:];v=F(whole)+F(int(a or '0',b),b**i)+F(int(c,b),b**i*(b**len(c)-1));assert v==f
 else:
  v=F(whole)+F(int(seq,b),b**len(seq));assert v<=f<v+F(1,b**len(seq)) and len(seq)==64
 assert int(r['prefix'],b)==((n%d)*b**32)//d
 assert int(r['approxInt'],b)==math.floor(float(n)/float(d))
 assert r['integerMatch']==(int(r['approxInt'],b)==whole)
 mismatch=next((i+1 for i,(a,z) in enumerate(zip(r['prefix'],r['approx'])) if a.upper()!=z.upper()),None)
 # recorded ordinal may be 1-based, verify definition below
 assert (r['firstMismatch'] is None)==(mismatch is None)
 if mismatch is not None: assert r['firstMismatch']==mismatch
 counts[(b,r['kind'])]+=1;counts['integer_mismatch']+=not r['integerMatch'];counts['prefix_mismatch']+=mismatch is not None
assert len(rows)==504
print('P219',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),len(rows),'exact rational reconstruction, prefix via floor, mismatch indexes',dict(counts))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  print('control ids',pg.locator('input').evaluate_all('(es)=>es.map(e=>[e.id,e.value])'))
  pg.locator('[data-s="0.1,2"]').click();assert pg.locator('#exact').inner_text()=='0.0(0011)'
  pg.locator('#base').fill('10');assert pg.locator('#result').is_hidden();pg.locator('#run').click();assert pg.locator('#exact').inner_text()=='0.1'
  for value,base in (('1152921504606846976','3'),('999999999999999999999999999999','2')):
   pg.locator('#source').fill(value);pg.locator('#base').fill(base);pg.locator('#run').click()
   assert not pg.locator('#result').is_hidden()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,value,base,pg.evaluate('document.documentElement.scrollWidth'))
   assert pg.locator('#status').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  pg.locator('#base').fill('1');pg.locator('#run').click();assert pg.locator('#result').is_hidden()
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert json.loads(Path(dl.value.path()).read_text())==rows
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote
  print(width,'cycle, stale clear, invalid base and complete export PASS');c.close()
 b.close()
