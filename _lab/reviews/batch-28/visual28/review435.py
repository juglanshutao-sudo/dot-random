import json,subprocess,sys,math,random,os
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(435)
rows=[[rng.uniform(0,10000) if i%2==0 else rng.uniform(-360,360) for i in range(6)] for k in range(240)]+[[10000,0,10000,-120,10000,120],[10000,0,10000,120,10000,-120],[10000,180,10000,180,10000,180],[0,360,0,-360,0,0],[1e-11,90,0,0,0,0]]
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>M.solve(...x))))"
got=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
a=np.exp(2j*np.pi/3);basis=np.array([[1,1,1],[1,a*a,a],[1,a,a*a]],complex)
for row,z in zip(rows,got):
 v=np.array(row[::2])*np.exp(1j*np.deg2rad(row[1::2]));coef=np.linalg.solve(basis,v)
 cv=lambda a:complex(*a)
 np.testing.assert_allclose([cv(z[k]) for k in ['zero','positive','negative']],coef,rtol=1e-11,atol=1e-10)
 np.testing.assert_allclose([cv(x) for x in z['rebuilt']],v,rtol=1e-11,atol=1e-10)
 assert abs(sum(abs(v)**2)-3*sum(abs(coef)**2))<1e-6
print('245 independent complex linear solves/reconstruction + Parseval energy PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.route('http**/*',lambda rr:rr.abort());pg.goto((r/'index.html').as_uri())
  for key in ['pos','neg','zero','single']:
   pg.click('#'+key);assert pg.locator('#rows tr').count()==3
  for k,v in zip(['am','aa','bm','ba','cm','ca'],[10000,359.9,10000,-359.9,10000,180]):pg.fill('#'+k,str(v))
  assert pg.locator('#rows tr').count()==0;pg.click('#solve');assert pg.locator('#rows tr').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  pg.fill('#bm','-1');pg.click('#solve');assert pg.locator('#rows tr').count()==0
  pg.click('#reset');assert pg.locator('#rows tr').count()==3 and not err;pg.close();print(w,'presets, extreme, stale, invalid, reset, SVG text bounds PASS')
 b.close()
