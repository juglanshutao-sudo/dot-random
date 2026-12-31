from pathlib import Path
import sys,os,json,random,subprocess,hashlib,math
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p855-seam-carving'
rng=random.Random(85554);cases=[]
for h in (2,3,5,7):
 for w in (2,3,5,7):
  for r in range(7):
   a=[[rng.randrange(0,256) if r%3 else (20 if x< w//2 else 200) for x in range(w)] for y in range(h)];m=[[int(x==w//2 or (x==1 and y%2)) for x in range(w)] for y in range(h)];cases.append((a,m,rng.randint(1,w-1)))
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,m,k])=>{let c=M.carve(a,m,k),r=M.resize(a,m,k);return {c,r,mc:M.metric(m,c.mask),mr:M.metric(m,r.mask)}})))"],input=json.dumps(cases),text=True,cwd=p))
def energy(a,y,x):
 h,w=len(a),len(a[0]);return abs(a[y][max(0,x-1)]-a[y][min(w-1,x+1)])+abs(a[max(0,y-1)][x]-a[min(h-1,y+1)][x])
def exhaustive(a):
 h,w=len(a),len(a[0]);best=math.inf
 def rec(y,last,c):
  nonlocal best
  if y==h:best=min(best,c);return
  for x in range(w) if y==0 else range(max(0,last-1),min(w,last+2)):rec(y+1,x,c+energy(a,y,x))
 rec(0,0,0);return best
def metric(m,o):
 a=list(map(sum,m));b=list(map(sum,o));return sum(abs(x-y) for x,y in zip(a,b))/len(a),sum(b)/sum(a)
nseam=0;wins=[0,0,0]
for (a,m,k),r in zip(cases,res):
 orig=a;mask=m
 for q in r['c']['history']:
  path=q['path'];assert len(path)==len(a) and all(0<=x<len(a[0]) for x in path) and all(abs(x-y)<=1 for x,y in zip(path,path[1:]));assert sum(energy(a,y,x) for y,x in enumerate(path))==q['cost']==exhaustive(a);a=[row[:x]+row[x+1:] for row,x in zip(a,path)];m=[row[:x]+row[x+1:] for row,x in zip(m,path)];nseam+=1
 assert a==r['c']['img'] and m==r['c']['mask']
 w=len(orig[0]);cols=[((2*x+1)*w)//(2*(w-k)) for x in range(w-k)]
 assert r['r']['img']==[[row[i] for i in cols] for row in orig] and r['r']['mask']==[[row[i] for i in cols] for row in mask]
 for q,out in [(r['mc'],m),(r['mr'],r['r']['mask'])]:
  e,a=metric(mask,out);assert abs(q['widthMAE']-e)<1e-10 and abs(q['areaRatio']-a)<1e-10
 wins[0 if r['mc']['widthMAE']<r['mr']['widthMAE'] else 1 if r['mc']['widthMAE']>r['mr']['widthMAE'] else 2]+=1
assert wins[0] and wins[1]
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#type').select_option('1');t.locator('#mask').uncheck()
  result=t.evaluate('()=>{let c=document.querySelector("#carved");return {w:c.width,h:c.height,pixels:[...c.getContext("2d").getImageData(0,0,c.width,c.height).data],out:result}}')
  rr=result['out'];assert result['w']==rr['w']-rr['k'] and result['h']==rr['h']
  expected=[v for line in rr['carve']['img'] for x in line for v in (x,x,x,255)];assert expected==result['pixels']
  t.locator('#mask').check();assert '目标宽度' in t.locator('#metrics').inner_text()
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh image/mask cases,',nseam,'seams brute enumerated; width-error wins/loss/tie',wins,hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
