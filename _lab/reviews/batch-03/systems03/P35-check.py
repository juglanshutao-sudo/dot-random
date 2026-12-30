from pathlib import Path
from playwright.sync_api import sync_playwright
import os, json, random, math, subprocess, hashlib, csv, io
root=(Path(__file__).resolve().parents[4]/'p35-thermal-paths')
sha=hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
print('entry SHA',sha)
assert sha=='fde9626341ceb59d757012e6bdeab93665f968b95ff55a2ccf909c7fe6b3b6fe'
import numpy as np
base=dict(area=2.,f=.25,La=.2,Lb=.4,ka=3.,kb=4.,hh=5.,hc=10.,Th=100.,Tc=20.)
cases=[base,dict(base,f=0),dict(base,f=1),dict(base,Th=20,Tc=100),dict(base,Th=50,Tc=50),dict(base,area=.0001,f=1,La=5,ka=.0001,hh=.01,hc=10000,Th=-273.15,Tc=1500)]
R=random.Random(39435)
for i in range(250):
 p=dict(area=10**R.uniform(-2,1),f=R.random(),La=10**R.uniform(-2,0),Lb=10**R.uniform(-2,0),ka=10**R.uniform(-2,2),kb=10**R.uniform(-2,2),hh=10**R.uniform(-1,3),hc=10**R.uniform(-1,3),Th=R.uniform(-100,1000),Tc=R.uniform(-100,1000));cases.append(p)
script="const M=require(process.argv[1]);let s='';process.stdin.on('data',c=>s+=c);process.stdin.on('end',()=>console.log(JSON.stringify(JSON.parse(s).map(p=>M.solve(p)))));"
out=json.loads(subprocess.check_output(['node','-e',script,str(root/'model.js')],input=json.dumps(cases),text=True))
def close(a,b,rel=1e-8,atol=1e-7): return math.isclose(a,b,rel_tol=rel,abs_tol=atol)
errs=[]
for i,(p,r) in enumerate(zip(cases,out)):
 A=p['area']; ga=p['f']*A*p['ka']/p['La']; gb=(1-p['f'])*A*p['kb']/p['Lb']; L=p['hh']*A; H=p['hc']*A; C=ga+gb
 # Direct 2x2 node-conductance system, with cold temperature origin to reduce cancellation.
 x,y=np.linalg.solve([[L+C,-C],[-C,H+C]],[L*(p['Th']-p['Tc']),0.])
 Q=H*y; qa=ga*(x-y);qb=gb*(x-y)
 for name,a,b in [('Q',r['Q'],Q),('T1',r['T1'],x+p['Tc']),('T2',r['T2'],y+p['Tc']),('Qa',r['Qa'],qa),('Qb',r['Qb'],qb),('balance',r['Qa']+r['Qb'],r['Q'])]:
  if not close(a,b):errs.append((i,name,a,b))
 assert min(p['Th'],p['Tc'])-1e-8<=r['T1']<=max(p['Th'],p['Tc'])+1e-8 and min(p['Th'],p['Tc'])-1e-8<=r['T2']<=max(p['Th'],p['Tc'])+1e-8
assert not errs,errs[:5]
assert out[1]['Ra'] is None and out[2]['Rb'] is None and out[4]['shareB'] is None and out[4]['Q']==0
print('256 independent direct KCL solves match, incl. branch switches, reverse, zero delta, parameter extreme')
# hand check: two conductances 7.5 and 15 W/K -> 22.5 W/K; convection 0.1 and 0.05 K/W, R 7/36? 0.1944444, Q=411.428571.
assert close(out[0]['Q'],80/(.1+1/22.5+.05))
print('hand check base Q=',out[0]['Q'],'T1=',out[0]['T1'],'T2=',out[0]['T2'],'Qa=',out[0]['Qa'],'Qb=',out[0]['Qb'])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844},accept_downloads=True,offline=True);err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url))
 p.goto((root/'index.html').as_uri());assert p.locator('#download').is_enabled()
 for k,v in base.items():p.locator('#'+k).fill(str(v))
 assert p.locator('#download').is_disabled() and p.locator('#rows tr').count()==0
 p.locator('#solve').click();assert p.locator('#download').is_enabled()
 with p.expect_download() as d:p.locator('#download').click()
 data=dict(list(csv.reader(io.StringIO(Path(d.value.path()).read_text())))[1:]);assert close(float(data['Q']),out[0]['Q'])
 p.locator('#f').fill('1');p.locator('#solve').click();assert '开路' in p.locator('#rows').inner_text()
 p.locator('#Tc').fill('100');p.locator('#solve').click();assert '无温差' in p.locator('#status').inner_text();assert '未定义' in p.locator('#flow-label').inner_text()
 p.locator('#Th').fill('20');p.locator('#solve').click();assert '右 → 左' in p.locator('#status').inner_text()
 p.locator('#ka').fill('');p.locator('#solve').click();assert p.locator('#download').is_disabled();assert p.locator('#rows tr').count()==0
 p.get_by_role('button',name='热桥例').click();assert 'B 52.632%' in p.locator('#flow-label').inner_text();assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
 p.screenshot(path='P35-mobile.png',full_page=True)
 assert not err and all(u.startswith(('file:','blob:','data:')) for u in req), (err,req)
 b.close()
print('independent 390px offline UI exact CSV, stale invalidation, open/zero/reverse, reset and no page error PASS')
