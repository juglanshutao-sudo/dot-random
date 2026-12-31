from pathlib import Path
import os,sys,json,gzip,hashlib,math,subprocess,random,bisect,collections
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p647-gray-histogram'
def verify(a,k,r):
 n=len(a);s=sorted(a);cmin=bisect.bisect_right(s,s[0]);lo=s[math.ceil(k*n/100)-1];hi=s[math.ceil((100-k)*n/100)-1]
 # order-statistic-based rank mapping, not histogram iteration
 eq=a if cmin==n else [math.floor(255*(bisect.bisect_right(s,v)-cmin)/(n-cmin)+.5) for v in a]
 st=a if lo==hi else [math.floor(255*max(0,min(1,(v-lo)/(hi-lo)))+.5) for v in a]
 assert r['eq']==eq and r['st']==st and r['lo']==lo and r['hi']==hi and r['clipped']==(sum(v<lo or v>hi for v in a) if lo!=hi else 0)
 for arr,key in [(a,'orig'),(eq,'eq'),(st,'st')]:
  c=collections.Counter(arr);m=r['metrics'][key];mean=sum(arr)/n;sd=math.sqrt(sum((v-mean)**2 for v in arr)/n);ent=-sum(v/n*math.log2(v/n) for v in c.values())
  assert m['hist']==[c[v] for v in range(256)] and math.isclose(m['sd'],sd,rel_tol=1e-10,abs_tol=1e-10) and math.isclose(m['entropy'],ent,abs_tol=1e-10) and m['sat']==c[0]+c[255] and m['levels']==len(c) and m['range']==max(arr)-min(arr)
# Read frozen raw archive and check digest if present.
e=p/'evidence';candidates=[x for x in e.iterdir() if x.name.endswith('.json.gz') or x.name in ('experiment.json','raw.json')];assert len(candidates)==1,candidates
f=candidates[0];raw=f.read_bytes();raw=gzip.decompress(raw) if f.suffix=='.gz' else raw
digests=[x for x in e.iterdir() if x.suffix=='.sha256' or x.name=='raw-sha256.txt'];assert not digests or hashlib.sha256(raw).hexdigest()==digests[0].read_text().split()[0]
data=json.loads(raw)
for r in data:verify(r['raw'],r['p'],r)
rng=random.Random(647);fresh=[{'x':[rng.randrange(256) for _ in range(rng.randrange(1,251))],'p':rng.choice([2,5,10])} for _ in range(80)]+[{'x':[v]*31,'p':k} for v in [0,103,255] for k in [2,5,10]]
out=json.loads(subprocess.check_output(['node','-e',"const H=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>H.compare(c.x,c.p))))"],cwd=p,input=json.dumps(fresh),text=True))
for c,r in zip(fresh,out):verify(c['x'],c['p'],r)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];t.on('pageerror',lambda e:errors.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#n').select_option('32');t.locator('#type').select_option('bimodal');t.locator('#p').select_option('10');assert t.locator('#csv').is_disabled();t.locator('#run').click();a=t.locator('#orig').evaluate("(c)=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)");ref=json.loads(subprocess.check_output(['node','-e',"const H=require('./core');console.log(JSON.stringify(H.compare(JSON.parse(require('fs').readFileSync(0)),10)))"],cwd=p,input=json.dumps(a),text=True));verify(a,10,ref)
  for key in ['eq','st']:assert t.locator('#'+key).evaluate("(c)=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)")==ref[key]
  assert not errors and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(fresh),'fresh order-statistic maps and actual dual browser Canvas pixels PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
