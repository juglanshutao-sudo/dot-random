from pathlib import Path
import sys,os,json,random,subprocess,hashlib,bisect
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p829-sorted-intersection-comparisons'
rng=random.Random(829);cases=[]
for i in range(240):
 n=rng.randrange(0,257);m=rng.choice([0,1,2,4,16,64,128,256,rng.randrange(0,257)]);a=sorted(rng.sample(range(-400,400),n));b=sorted(rng.sample(range(-400,400),m));cases.append((a,b))
cases.extend([([200],list(range(256))),(list(range(256)),list(range(256))),([1,3,5],[2,4,6])])
# Instrument actual key comparisons by wrapping Math.sign; this matches declared key comparisons independent of returned counts.
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),orig=Math.sign;console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,b])=>{let n=0;Math.sign=x=>{n++;return orig(x)};let l=M.linear(a,b),lc=n;n=0;let g=M.gallop(a,b),gc=n;Math.sign=orig;return {l,g,lc,gc}})))"],input=json.dumps(cases),text=True,cwd=p));wins=[0,0,0];compare_total=0
for (a,b),r in zip(cases,out):
 exp=sorted(set(a)&set(b));l,g=r['l'],r['g'];assert l['out']==g['out']==exp and l['cmp']==r['lc']==len(l['trace']) and g['cmp']==r['gc']==sum(t['cmp'] for t in g['trace'])
 small,large=(a,b) if len(a)<=len(b) else (b,a);pos=0
 for x,t in zip(small,g['trace']):
  assert t['x']==x and t['start']==pos
  j=bisect.bisect_left(large,x,pos);found=j<len(large) and large[j]==x
  assert t['found']==found and t['end']==j+found;pos=j+found
 compare_total+=r['lc']+r['gc'];wins[0 if l['cmp']<g['cmp'] else 1 if g['cmp']<l['cmp'] else 2]+=1
assert wins[0]>0 and wins[1]>0
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#a').fill('0 2 4 9 12');t.locator('#b').fill('1 2 3 4 7 10 12');t.locator('#go').click()
  assert t.locator('#visual .pill.hot').all_inner_texts()==['2','4','12']
  t.locator('#a').fill('0 4 2');t.locator('#go').click();assert t.locator('#err').inner_text()
  t.locator('#a').fill('2 4');t.locator('#go').click();assert not t.locator('#err').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh sets, exact brute intersection, direct bisect cursor and instrumented',compare_total,'key comparisons; wins merge/gallop/tie',wins,'actual dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
