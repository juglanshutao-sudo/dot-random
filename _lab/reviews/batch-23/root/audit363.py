from pathlib import Path
import json,gzip,hashlib,os,codecs
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p363-*'))
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/experiment-original.sha256').read_text();ds=json.loads(raw);assert len(ds)==384
def check(r):
 data=r['text'].encode('utf-8');tail=r['tail'];expected=data[:len(data)-tail];chunks=[];s=r['seed'];i=0
 while i<len(expected):
  if s is None:n=r['size']
  else:
   s=(1664525*s+1013904223)%2**32;n=1+s*r['size']//2**32
  chunks.append(expected[i:i+n]);i+=n
 assert list(expected)==r['bytes'] and [list(x) for x in chunks]==r['chunks']
 inc=codecs.getincrementaldecoder('utf-8')(errors='replace');stream=''.join(inc.decode(c,final=False) for c in chunks)+inc.decode(b'',final=True);separate=''.join(c.decode('utf-8',errors='replace') for c in chunks)
 assert stream==r['stream'] and separate==r['separate']
 assert stream.count('\ufffd')==r['streamReplacement'] and separate.count('\ufffd')==r['separateReplacement']
 assert (stream==r['text'])==r['streamExact'] and (separate==r['text'])==r['separateExact']
 def fails(c):
  try:c.decode('utf-8','strict');return False
  except UnicodeDecodeError:return True
 assert fails(expected)==r['streamFatal'] and any(fails(c) for c in chunks)==r['separateFatal']
 cuts=[];i=0
 for c in chunks[:-1]:
  i+=len(c);cuts.append(i)
 assert sum((expected[i]&0xc0)==0x80 for i in cuts)==r['boundary']
for r in ds:check(r)
complete=[r for r in ds if not r['tail']];truncated=[r for r in ds if r['tail']]
print('384 cases exact independent Python UTF8 incl seed splits, incremental/fatal/BOM; complete group count',len(complete),'stream exact',sum(r['streamExact'] for r in complete),'separate exact',sum(r['separateExact'] for r in complete),'separate replacements',sum(r['separateReplacement'] for r in complete),'truncated',len(truncated),'one replacement',sum(r['streamReplacement']==1 for r in truncated))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  q=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  text='\ufeff甲🌟é𐐀';q.locator('#text').fill(text);q.locator('#size').fill('2');q.locator('#seed').fill('4294967295');q.locator('#tail').fill('3');assert q.locator('#result').is_hidden();q.locator('#run').click()
  with q.expect_download() as dl:q.locator('#download').click()
  r=json.loads(dl.value.path().read_text());print('export keys',list(r));r.update(text=text,size=2,seed=4294967295,tail=3);check(r)
  q.locator('#size').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not req;q.close();print(width,'actual offline BOM+multibyte+partial+seed boundary+export+invalid PASS')
 b.close()
print('SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
