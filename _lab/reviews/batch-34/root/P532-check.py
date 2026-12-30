import os,sys,math,json,random,subprocess,hashlib
import numpy as np
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p532-twoport-abcd-order'
rng=random.Random(532);qs=[[1,1,.5,1,1,2],[.1,0,0,0,0,.1],[5,5,5,5,5,5]]+[[rng.uniform(.1,5),rng.uniform(0,5),rng.uniform(0,5),rng.uniform(0,5),rng.uniform(0,5),rng.uniform(.1,5)] for _ in range(200)]
q=json.loads(subprocess.check_output(['node','-e','const a=require("./model.js");const u=JSON.parse(process.argv[1]);console.log(JSON.stringify(u.map(v=>a.calc(...v))))',json.dumps(qs)],cwd=p))
cx=lambda r:complex(*r)
for (R,L,G,C,w,rl),result in zip(qs,q):
 Z=complex(R,w*L);Y=complex(G,w*C);load=1/rl
 # solve independent nodal KCL for each topology, not cascade ABCD products
 vsp=np.linalg.solve(np.array([[1/Z+Y+load]],complex),np.array([1/Z],complex))[0]
 vps=np.linalg.solve(np.array([[1/Z+load]],complex),np.array([1/Z],complex))[0]
 for r,v in zip(result,[vsp,vps]):
  assert abs(cx(r['V'])-v)<1e-10 and abs(cx(r['det'])-1)<1e-10
  assert abs(r['gain']-abs(v))<1e-10
 # input branch currents include shunt at input in PS
 assert abs(cx(result[0]['I'])-(1-vsp)/Z)<1e-10
 assert abs(cx(result[1]['I'])-(Y+(1-vps)/Z))<1e-10
print('independent nodal solve',len(qs)*2,'topologies PASS')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);e=[];pg.on('pageerror',lambda x:e.append(str(x)));pg.goto((p/'index.html').as_uri());pg.locator('#w').fill('0');assert pg.locator('#rows').inner_html()=='';pg.locator('#solve').click();assert pg.locator('#rows tr').count()==7
  values=pg.locator('#metrics b').all_text_contents();assert abs(float(values[0])-1/2)<1e-5 and abs(float(values[1])-2/3)<1e-5,values
  pg.locator('#R').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();assert pg.locator('#rows').inner_html()=='';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not e;pg.close()
 b.close()
print('PASS native DC topology, invalid/stale, dual width SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
