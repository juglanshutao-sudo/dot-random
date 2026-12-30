from pathlib import Path
import os,sys,gzip,hashlib,json,math,statistics,collections,re
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p491-*'))
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip();samples=json.loads(raw)['samples']
def metric(rects,leading,width):
 # Cluster by center distance from first visible glyph's baseline, not by
 # absolute line box center or author metric routine.
 origin=min(x['y']+x['h']/2 for x in rects);groups=collections.defaultdict(list)
 for x in rects:groups[round((x['y']+x['h']/2-origin)/leading)].append(x)
 keys=sorted(groups);assert keys==list(range(len(keys)))
 extent=[(min(x['x'] for x in groups[i]),max(x['x']+x['w'] for x in groups[i])) for i in keys];ws=[b-a for a,b in extent]
 return dict(count=len(ws),variance=statistics.pvariance(ws),mean=statistics.mean(ws),last=ws[-1],lastRatio=ws[-1]/width,overflow=max(0,*[-a for a,b in extent],*[b-width for a,b in extent]))
def check(z):
 v=z['v']
 for d in z['results']:
  m=metric(d['rects'],v['leading'],v['width']);assert d['mode']==d['computed']
  for key,num in m.items():assert math.isclose(d['metrics'][key],num,abs_tol=1e-9,rel_tol=1e-12),(v,d['mode'],key,num,d['metrics'][key])
for z in samples:check(z)
for mode in ('wrap','balance','pretty'):
 vals=[next(d['metrics']['variance'] for d in z['results'] if d['mode']==mode) for z in samples];print(mode,len(vals),'independent variance mean',statistics.mean(vals))
print('P491 192 conditions, 576 native archive line metrics, gzip SHA verified')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (1440,320):
  c=b.new_context(viewport={'width':w,'height':900},offline=True);q=c.new_page();err=[];remote=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for source,lang,width in [('The careful maker keeps a tiny notebook beside the lathe','en',180),('纸上记录机械结构的力和位移，每一次都重新核对。','zh',140)]:
   q.locator('#text').fill(source);q.locator('#lang').select_option(lang);q.locator('#width').fill(str(width));assert q.locator('#out').is_hidden();q.locator('#run').click();assert q.locator('#out').is_visible()
   for mode in ['wrap','balance','pretty']:
    # Collect live range rectangles directly from real visible elements; no author method.
    rr=q.locator('#'+mode).evaluate('''el=>{const box=el.getBoundingClientRect(),n=el.firstChild,rects=[];for(let i=0;i<n.length;i++){if(/\s/.test(n.textContent[i]))continue;let x=new Range();x.setStart(n,i);x.setEnd(n,i+1);for(const t of x.getClientRects())if(t.width>0)rects.push({x:t.x-box.x,y:t.y-box.y,w:t.width,h:t.height})}return {rects,leading:parseFloat(getComputedStyle(el).lineHeight),width:box.width}}''')
    m=metric(**rr);txt=q.locator('#m'+mode.capitalize()).inner_text();nums=re.findall(r'[\d.]+',txt);assert int(nums[0])==m['count'] and abs(float(nums[1])-m['variance'])<=.051 and abs(float(nums[2])-m['lastRatio']*100)<=.051 and abs(float(nums[3])-m['overflow'])<=.051,(mode,m,txt)
  q.locator('#width').fill('999');q.locator('#run').click();assert q.locator('#out').is_hidden()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;c.close();print(w,'independent real visible range two languages, all strategies/metrics/stale/invalid PASS')
 b.close()
print('P491 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
