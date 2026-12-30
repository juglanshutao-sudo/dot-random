import json,subprocess,sys,random,math,os,cmath
from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]).resolve();rng=random.Random(483)
rows=[[rng.uniform(.1,5),rng.uniform(1,100),rng.uniform(-100,100),rng.uniform(0,1000),rng.uniform(-100,100)] for _ in range(240)]
rows += [[5,1,-100,0,100],[5,1,100,1,-100],[.1,100,-100,1000,-100],[5,100,100,100,-100]]
js="const M=require(process.argv[1]);let r=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(r.map(x=>M.solve(...x))))"
zs=json.loads(subprocess.run(['node','-e',js,str(r/'model.js')],input=json.dumps(rows),text=True,capture_output=True,check=True).stdout)
for row,z in zip(rows,zs):
 V,Rs,Xs,Rl,Xl=row;Zs=complex(Rs,Xs);Zl=complex(Rl,Xl);I=V/(Zs+Zl);Sl=Zl*I*I.conjugate();Ss=Zs*I*I.conjugate();Sv=V*I.conjugate();Pmax=(Zs.conjugate()*(V/(Zs+Zs.conjugate()))**2).real
 for a,b in [(z['Ir'],I.real),(z['Ii'],I.imag),(z['P'],Sl.real),(z['Q'],Sl.imag),(z['loss'],Ss.real),(z['sourceP'],Sv.real),(z['Pmax'],Pmax),(z['fraction'],Sl.real/Pmax),(z['eff'],(Sl.real/Sv.real if Sv.real else 0)),(z['balance'],0)]:assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10)
 assert z['P']<=Pmax+1e-10
 # derivative of P(Rl) with Xl=0 at optimum sqrt(Rs²+Xs²).
 x=z['realBest']; derivative=(Rs+x)**2+Xs**2-2*x*(Rs+x);assert abs(derivative)<1e-10
print(len(rows),'independent complex RMS KVL and complex power / optimum derivative PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda rr:rr.abort());q.goto((r/'index.html').as_uri())
  for args in [[5,1,100,1000,100],[.1,100,-100,0,-100],[5,1,-100,1,100]]:
   for k,v in zip(['V','Rs','Xs','Rl','Xl'],args):q.fill('#'+k,str(v))
   assert not q.locator('#metrics').inner_text();q.click('#solve');assert q.locator('#rows tr').count()==7
   assert q.locator('svg text').evaluate_all('(els)=>els.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.click('#match');assert '100.000%' in q.locator('#metrics').inner_text();q.click('#real');assert q.locator('#Xl').input_value()=='0';q.fill('#Rs','0');q.click('#solve');assert not q.locator('#metrics').inner_text();q.click('#reset');assert q.locator('#rows tr').count()==7 and not err;q.close();print(w,'extreme outside plot, zero load, conjugate optimum and pure optimal, invalid/stale/reset, svg bbox PASS')
 b.close()
