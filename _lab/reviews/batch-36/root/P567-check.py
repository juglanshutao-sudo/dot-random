from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess,itertools
import numpy as np
from scipy.spatial import ConvexHull
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p567-enclosing-circle'
rows=json.loads((p/'evidence/raw.json').read_text())
def optimal(a):
 P=np.unique(np.array(a,float),axis=0);center=P[0];radius=0;Q=P
 if len(P)>2 and np.linalg.matrix_rank(P-P[0])==2:Q=P[ConvexHull(P).vertices]
 best=(float('inf'),None)
 def trial(c,r):
  nonlocal best
  if r<best[0] and np.max(np.linalg.norm(P-c,axis=1))<=r+1e-8:best=(r,c)
 for a in Q:trial(a,0)
 for a,b in itertools.combinations(Q,2):c=(a+b)/2;trial(c,np.linalg.norm(a-c))
 if len(Q)>=3:
  for a,b,c in itertools.combinations(Q,3):
   A=2*np.vstack([b-a,c-a]);rhs=np.array([b@b-a@a,c@c-a@a])
   if abs(np.linalg.det(A))>1e-9:
    z=np.linalg.solve(A,rhs);trial(z,np.linalg.norm(a-z))
 return best
maxerr=0
for r in rows:
 R,C=optimal(r['p'])
 for k in ['inc','ex']:
  a=r[k]['c'];maxerr=max(maxerr,abs(a['r']-R),np.linalg.norm(np.array([a['x'],a['y']])-C));assert all(math.hypot(x-a['x'],y-a['y'])<=a['r']+1e-7 for x,y in r['p'])
assert maxerr<1e-7
rng=random.Random(567);fresh=[([[rng.randrange(-50,51),rng.randrange(-50,51)] for _ in range(rng.randint(4,24))],rng.randrange(2**32)) for _ in range(120)]
out=json.loads(subprocess.check_output(['node','-e','let C=require("./core.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(([a,s])=>C.compare(a,s))))',json.dumps(fresh)],cwd=p))
for (a,_),r in zip(fresh,out):
 R,C=optimal(a);c=r['inc']['c'];assert abs(c['r']-R)<1e-7 and np.linalg.norm(np.array([c['x'],c['y']])-C)<1e-7
print('convex hull support candidates',len(rows),'stored and',len(fresh),'new, max archived discrepancy',maxerr)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri())
  pg.locator('#type').select_option('duplicate');assert pg.locator('#metrics').inner_html()=='';pg.locator('#run').click();assert '半径 0.00000' in pg.locator('#metrics').inner_text();pg.locator('#order').fill('-1');pg.locator('#run').click();assert '整数' in pg.locator('#status').inner_text() and pg.locator('#plot').inner_html()=='';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS actual duplicates/invalid, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
