import sys,json,subprocess,itertools,math,xml.etree.ElementTree as ET
from pathlib import Path
import mpmath as mp
import numpy as np
p=Path(sys.argv[1]).resolve();mp.mp.dps=60
def truth(a,b,t):
 angle=mp.mpf(t)*mp.pi/180
 x=1/mp.mpf(a)-mp.cos(angle)/b;y=-mp.sin(angle)/b;f=mp.sqrt(x*x+y*y)
 return np.array([float(x),float(y)]),float(f),float(1/f) if f else math.inf
def checksvg(txt,a,b,t,m):
 tree=ET.fromstring(txt);s='{http://www.w3.org/2000/svg}';u,f,d=truth(a,b,t)
 patterns={e.get('id'):e for e in tree.findall('.//'+s+'pattern')}
 assert set(patterns)=={'a','b'}
 for id,pitch,angle in [('a',a,0),('b',b,t)]:
  e=patterns[id];assert float(e.get('width'))==pitch and float(e.get('height'))==pitch
  assert e.get('patternTransform')==f'translate(300 300) rotate({angle:g})'
 layers={e.get('class') for e in tree.findall(s+'rect')} - {None}
 assert layers==({'layer-a','layer-b'} if m in ('grid','both') else {'layer-a'} if m=='first' else {'layer-b'} if m=='second' else set())
 guides=tree.findall(s+'line')
 if m not in ('both','beat'):assert not guides;return
 if f==0:assert not guides and tree.find(s+'text') is not None;return
 norm=u/f;norm2=np.array([-norm[1],norm[0]])
 assert len(guides)==2*(2*math.ceil(430/d)+1)
 for i,e in enumerate(guides):
  a1=np.array([float(e.get(x)) for x in ['x1','y1']]);b1=np.array([float(e.get(x)) for x in ['x2','y2']]);n=norm if i%2==0 else norm2;k=i//2-math.ceil(430/d)
  tol_dir=0.1 if d>1e9 else 1e-8
  tol_pos=d*1e-3 if d>1e9 else 1e-8
  assert abs((a1-b1)@n)<tol_dir and abs(((a1+b1)/2-300)@n-k*d)<tol_pos
cases=[[a,b,t] for a,b,t in itertools.product([8,8.25,18,20,39.75,40],[8,18,20,40],[-30,-5,-.25,0,.25,5,30])]+[[18,18+1e-10,1e-10],[18,18,1e-12]]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[M.beat(...a),['grid','both','beat','first','second'].map(m=>M.svg(...a,m))])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)));delta=0
for (a,b,t),(r,svgs) in zip(cases,out):
 u,f,d=truth(a,b,t);delta=max(delta,np.max(abs(np.array(r['u'])-u)));assert np.max(abs(np.array(r['u'])-u))<1e-15 and abs(r['freq']-f)<1e-15
 if f:assert abs(r['period']-d)/d<.001
 else:assert r['period'] is None and r['normal'] is None
 for m,s in zip(['grid','both','beat','first','second'],svgs):checksvg(s,a,b,t,m)
print(len(cases),'configurations, 60-digit reciprocal vectors, 5 SVG modes each; max vector delta',delta)
