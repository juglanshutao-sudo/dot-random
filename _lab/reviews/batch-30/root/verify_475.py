from pathlib import Path
import sys,os,hashlib,json,gzip
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p475-*'))
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip();rows=json.loads(raw)['samples']
def check(q):
 u=q['text'].encode('utf-16-le','surrogatepass');n=len(u)//2;c=q['capacity'];whole=u.decode('utf-16-le','replace').encode('utf-8');assert q['whole']==list(whole) and q['units']==n
 for mode in ['fixed','adaptive','naive']:
  z=q[mode];at=0;buf=b'';fallback=False;count=0
  for step in z['trace']:
   assert step['offset']==at
   if mode=='naive':
    k=min(c,n-at);bs=u[at*2:(at+k)*2].decode('utf-16-le','replace').encode('utf-8')
   else:
    cap=4 if fallback else c;assert step['capacity']==cap and step['fallback']==fallback
    # enumerate every possible UTF-16 prefix, excluding cuts inside legal
    # surrogate pair, then select largest independently encoded prefix that fits.
    candidates=[]
    for k0 in range(n-at+1):
     end=at+k0
     if 0<end<n:
      prev=int.from_bytes(u[2*(end-1):2*end],'little');nxt=int.from_bytes(u[2*end:2*(end+1)],'little')
      if 0xd800<=prev<=0xdbff and 0xdc00<=nxt<=0xdfff:continue
     bb=u[2*at:2*end].decode('utf-16-le','replace').encode('utf8')
     if len(bb)<=cap:candidates.append((k0,bb))
    k,bs=max(candidates,key=lambda x:x[0]);assert step['spare']==cap-len(bs) and step['tail']==[165]*(cap-len(bs)) and step['remaining']==n-at-k
    count+=int(fallback);fallback=(k==0 and mode=='adaptive')
   assert step['read']==k and step['written']==len(bs) and step['bytes']==list(bs)
   at+=k;buf+=bs
  assert z['bytes']==list(buf) and z['read']==at and z['complete']==(at==n) and z['exact']==(buf==whole) and z['prefix']==whole.startswith(buf), (q['label'],c,mode)
  if mode=='adaptive':assert z['complete'] and z['exact'] and z['fallbacks']==count and len(z['trace'])<=2*n
for q in rows:check(q)
print('P475 gzip uncompressed SHA exact; 160 archived native cases independently checked using UTF16 prefix enumeration and Python codecs')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (1440,320):
  context=b.new_context(viewport={'width':w,'height':900},offline=True);q=context.new_page();err=[];remote=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for s,cap in [('A🌿B',2),('\udc00\ud800x',0),('a\ufeffe\u0301🦆',4)]:
   q.locator('#text').fill(json.dumps(s,ensure_ascii=True));q.locator('#capacity').fill(str(cap));assert q.locator('#out').is_hidden()
   q.locator('#run').click();assert '完全一致' in q.locator('#adaptiveInfo').inner_text()
   assert q.locator('#out').is_visible()
   q.locator('#trace').select_option('adaptive');assert q.locator('#steps tr').count()>0
  q.locator('#capacity').fill('65');q.locator('#run').click();assert q.locator('#out').is_hidden()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;print(w,'independent valid/lone surrogate/zero/invalid buffer actual browser PASS');context.close()
 b.close()
print('P475 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
