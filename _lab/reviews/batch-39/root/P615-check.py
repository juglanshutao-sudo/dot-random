from pathlib import Path
import sys,json,subprocess,random,os,hashlib,math,itertools,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p615-polyline-budget'
def crossing(q):
 count=0
 for i,j in itertools.combinations(range(len(q)-1),2):
  if j==i+1:continue
  a,b,c,d=q[i],q[i+1],q[j],q[j+1];u=b-a;v=d-c;w=c-a;mat=np.column_stack([u,-v]);det=np.linalg.det(mat)
  if abs(det)<1e-9:continue
  s,t=np.linalg.solve(mat,w)
  if 1e-10<s<1-1e-10 and 1e-10<t<1-1e-10:count+=1
 return count
def geometric(p,r,k):
 q=np.array(p,dtype=float);ids=r['keep'];assert len(ids)==k==len(set(ids));assert ids==sorted(ids) and ids[0]==0 and ids[-1]==len(q)-1
 s=q[ids];dist=[]
 for a,b in zip(s[:-1],s[1:]):
  v=b-a;l=v@v;u=np.clip(((q-a)@v)/l,0,1) if l else np.zeros(len(q));dist.append(np.linalg.norm(q-a-u[:,None]*v,axis=1))
 e=np.min(np.array(dist),axis=0);assert abs(e.max()-r['max'])<1e-9 and abs(e.mean()-r['mean'])<1e-9;assert crossing(s)==r['cross']
 return e.max()
def check(d):
 assert crossing(np.array(d['p'],dtype=float))==d['originalCross']
 for k in ['vw','rdp']:geometric(d['p'],d[k],d['k'])
data=json.loads((p/'evidence/raw.json').read_text());rng=random.Random(615);cases=[dict(p=[[i,rng.randrange(-15,16)] for i in range(n)],k=k) for n in [8,12,20] for k in range(2,min(8,n)+1) for _ in range(3)]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.compare(c.p,c.k))))"],cwd=p,input=json.dumps(cases),text=True))
for d in data:check(d)
for c,d in zip(cases,out):check({**c,**d})
# Independent exhaustive same-budget optimum lower bound on max point distance for a small case.
c=cases[9];v=out[9];q=np.array(c['p'],dtype=float);k=c['k'];best=float('inf')
for mid in itertools.combinations(range(1,len(q)-1),k-2):
 s=q[[0,*mid,len(q)-1]];ee=[]
 for a,b in zip(s[:-1],s[1:]):
  w=b-a;ee.append(np.linalg.norm(q-a-np.clip((q-a)@w/(w@w),0,1)[:,None]*w,axis=1))
 best=min(best,np.min(ee,axis=0).max())
assert best<=min(v['vw']['max'],v['rdp']['max'])+1e-9
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#set').select_option('3');assert '比较' in t.locator('#status').inner_text();t.locator('#run').click();assert t.locator('#v circle').count()==t.locator('#r circle').count();assert t.locator('#v path').count()==2;assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archive +',len(out),'fresh independent projection/linear-system crossing and fixed budget witnesses; small exact lower bound',best,'VW/RDP',v['vw']['max'],v['rdp']['max'],'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
