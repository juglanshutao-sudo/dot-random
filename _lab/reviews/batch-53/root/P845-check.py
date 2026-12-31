from pathlib import Path
import sys,os,json,random,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p845-monotone-matrix-search-compare'
rng=random.Random(845);cases=[]
for h,w in [(1,20),(20,1),(2,20),(20,2),(5,5),(20,20),(7,14),(14,7)]:
 for rep in range(30):
  x=sorted(rng.randrange(-100,100) for _ in range(h));y=sorted(rng.randrange(-100,100) for _ in range(w));a=[[i+j for j in y] for i in x];t=rng.choice([rng.choice(rng.choice(a)),rng.randrange(-200,200),-201,201]);cases.append((a,t))
cases.extend([([[0]*20],0),([[0] for _ in range(20)],0)])
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),orig=Math.sign;console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,t])=>{let n=0;Math.sign=x=>{n++;return orig(x)};let s=M.stairs(a,t),sc=n;n=0;let r=M.rowBinary(a,t),rc=n;Math.sign=orig;return {s,r,sc,rc}})))"],input=json.dumps(cases),text=True,cwd=p));wins=[0,0,0];ncmp=0
for (a,t),q in zip(cases,res):
 truth=any(t in x for x in a);s,r=q['s'],q['r']
 assert (s['found'] is not None)==(r['found'] is not None)==truth
 for z,n in [(s,q['sc']),(r,q['rc'])]:
  assert z['cmp']==n==len(z['trace'])
  if z['found'] is not None:assert a[z['found'][0]][z['found'][1]]==t
  for tr in z['trace']:assert tr['v']==a[tr['r']][tr['c']] and tr['d']==(tr['v']>t)-(tr['v']<t)
 for x,y in zip(s['trace'],s['trace'][1:]):assert (y['r'],y['c'])==(x['r']+(x['d']<0),x['c']-(x['d']>0))
 assert s['cmp']<=len(a)+len(a[0])-1;ncmp+=s['cmp']+r['cmp'];wins[0 if s['cmp']<r['cmp'] else 1 if r['cmp']<s['cmp'] else 2]+=1
assert wins[0]>0 and wins[1]>0
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#a').fill('1 3 5;2 4 6;3 5 8');t.locator('#t').fill('4');t.locator('#go').click();assert not t.locator('#err').inner_text() and '找到' in t.locator('#result').inner_text()
  t.locator('#t').fill('7');t.locator('#go').click();assert not t.locator('#err').inner_text() and ('未找到' in t.locator('#result').inner_text() or '不存在' in t.locator('#result').inner_text())
  t.locator('#a').fill('3 1;2 4');t.locator('#go').click();assert t.locator('#err').inner_text()
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh aspect/target matrices, direct membership and actual instrumented',ncmp,'key comparisons; staircase/rowBinary/ties',wins,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
