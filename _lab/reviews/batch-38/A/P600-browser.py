from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P600-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
presets=[[[1,2],[2,9],[8,1],[9,8]],[[1,1],[5,9],[9,1]],[[1,1],[2,9],[5,2],[7,8],[9,4]]]
for w in [320,1440]:
 with page_at(p,w) as pg:
  ks=pg.locator('#k option').evaluate_all('(xs)=>xs.map(e=>e.value)') or []
  if not ks:ks=[pg.locator('#k').get_attribute('min'),pg.locator('#k').get_attribute('max')]
  for j,k,i,xy,t in [(0,int(ks[-1]),2,[.2,9.8],.37),(1,int(ks[0]),0,[0,0],.81),(2,int(ks[-1]),3,[10,10],.13)]:
   pg.locator('#preset').select_option(str(j));pg.locator('#point').select_option(str(i));pg.evaluate('([k,x,y])=>{for(let [id,v] of [["k",k],["x",x],["y",y]]){let e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}}',[k,*xy]);assert pg.locator('#plot path').count()==0
   pg.locator('#run').click();pg.locator('#t').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',t)
   pts=[q.copy() for q in presets[j]];pts[i]=xy;exp=R.elevate(pts,k)
   rows=[[float(v) for v in r.locator('td').all_inner_texts()[1:]] for r in pg.locator('#table tr').all()[1:]];assert np.allclose(rows,exp,rtol=0,atol=.0000051)
   paths=pg.locator('#plot path').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("d"))')[1:]
   assert len(paths)==4
   true=R.bez(pts,np.linspace(0,1,401))
   for path,a in zip(paths,[pts,exp,true,true]):
    xy0=np.array([list(map(float,x.split())) for x in re.findall(r'[ML]([^ML]+)',path)]);assert np.allclose(xy0,np.asarray(a)*[43,-43]+[45,475],rtol=0,atol=.000501)
   t0=float(pg.locator('#t').input_value());out=R.bez(pts,t0);circle=pg.locator('#plot circle').last.evaluate('e=>[+e.getAttribute("cx"),+e.getAttribute("cy")]');assert np.allclose(circle,out*[43,-43]+[45,475],atol=1e-12)
  pg.locator('#x').fill('11');pg.locator('#run').click();assert '坐标' in pg.locator('#status').inner_text() and pg.locator('#plot path').count()==0
  print('PASS actual offline',w,'3 edited presets at degree bounds, full elevated table and original/elevated SVG 401 samples, probe, stale invalid')
