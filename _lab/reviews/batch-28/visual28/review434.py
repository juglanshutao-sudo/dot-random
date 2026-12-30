import json,subprocess,sys,math,random,os
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve()
rng=random.Random(434)
rows=[]
for mode in ['rect','delta']:
 for k in range(150):
  eps=[rng.uniform(-10000,10000) for _ in range(3)]
  E=rng.uniform(1,400);nu=rng.uniform(0,.49)
  rows.append([mode,*eps,E,nu])
 for eps in [[100,100,100],[100,-100,100],[1e4,-1e4,1e4],[-1e4,1e4,-1e4],[0,0,0]]:
  rows.append([mode,*eps,400,.49])
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>M.solve(...x))))"
got=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
for row,z in zip(rows,got):
 mode,a,b,c,E,nu=row
 th=np.deg2rad([0,45,90] if mode=='rect' else [0,60,120])
 A=np.column_stack((np.cos(th)**2,np.sin(th)**2,np.sin(th)*np.cos(th)))
 x,y,g=np.linalg.solve(A,[a,b,c]);T=np.array([[x,g/2],[g/2,y]])
 vals,vec=np.linalg.eigh(T)
 S=E*1e-3/(1-nu**2)*np.array([[x+nu*y,g*(1-nu)/2],[g*(1-nu)/2,y+nu*x]])
 svals=np.linalg.eigvalsh(S)
 np.testing.assert_allclose([z['x'],z['y'],z['g'],z['e2'],z['e1'],z['sx'],z['sy'],z['tau'],z['s2'],z['s1']],[x,y,g,*vals,S[0,0],S[1,1],S[0,1],*svals],atol=5e-10,rtol=1e-11)
 if vals[1]-vals[0]>1e-8:
  d=np.array([math.cos(math.radians(z['t'])),math.sin(math.radians(z['t']))]);assert abs(np.dot(d,vec[:,1]))>1-1e-12
 else:assert z['t'] is None
print('310 independent numpy linear solve, strain/stress eigenvalues, direction eigvector cases PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.route('http**/*',lambda rr:rr.abort());pg.goto((r/'index.html').as_uri())
  for mode in ['rect','delta']:
   pg.select_option('#mode',mode)
   for k,v in zip(['a','b','c','E','nu'],[10000,-10000,10000,400,.49]):pg.fill('#'+k,str(v))
   assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==3
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
   for k in ['a','b','c']:pg.fill('#'+k,'-10000')
   pg.click('#solve');assert '不唯一' in pg.locator('#metrics').inner_text()
   pg.fill('#a','');pg.click('#solve');assert pg.locator('#rows tr').count()==0
  assert not err;pg.close();print(w,'extreme rect/delta, repeated input/stale, isotropic tie, empty rejection, SVG text bounds PASS')
 b.close()
