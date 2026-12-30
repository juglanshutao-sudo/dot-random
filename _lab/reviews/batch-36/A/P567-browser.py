from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P567-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  ns=[int(x) for x in pg.locator('#n option').evaluate_all('(xs)=>xs.map(e=>e.value)')]
  cases=[(ns[0],'duplicate',0,4294967295),(ns[-1],'line',7,33),(ns[-1],'random',81,7),(ns[-1],'cluster',123,15)]
  for n,t,seed,order in cases:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#plot circle").length)throw Error("stale");document.getElementById("run").click()}',dict(n=n,type=t,seed=seed,order=order))
   # get generated points via source-independent LCG and type formulas.
   s=seed;pts=[]
   for i in range(n):
    if t=='duplicate':pts.append([3,-2]);continue
    if t=='line':z=i-((n-1)//2);pts.append([z,2*z]);continue
    s=(1664525*s+1013904223)%2**32;x=s/2**32;s=(1664525*s+1013904223)%2**32;y=s/2**32
    pts.append([math.floor(x*7)-3+(15 if i==0 else 0),math.floor(y*7)-3] if t=='cluster' else [math.floor(x*41)-20,math.floor(y*41)-20])
   txt=pg.locator('#metrics > div').all_inner_texts(); circs=[]
   for v in txt[:2]:
    a,b,r=map(float,re.findall(r'[-+]?\d+\.\d+',v)[:3]);circs.append([a,b,r])
   q=pg.locator('#plot circle').evaluate_all('(xs)=>xs.map(e=>["cx","cy","r"].map(k=>+e.getAttribute(k)))');assert len(q)==n+4
   # actual SVG coordinate projection reconstruct center/r from precise circle and independent points; solve scale using distinct points or known point coordinate.
   for a,b in zip(q[4:],pts):
    if b[0]:sc=(a[0]-260)/b[0];break
    if b[1]:sc=(215-a[1])/b[1];break
   else:sc=180
   assert sc>0 and np.allclose([[(v[0]-260)/sc,(215-v[1])/sc] for v in q[4:]],pts,atol=1e-9)
   for k,i in enumerate([0,2]):
    c=dict(x=(q[i][0]-260)/sc,y=(215-q[i][1])/sc,r=q[i][2]/sc);R.cert(pts,c);assert np.allclose(circs[k],list(c.values()),atol=.0000051,rtol=0)
  pg.locator('#seed').fill('-1');pg.locator('#run').click();assert '种子' in pg.locator('#status').inner_text() and pg.locator('#plot circle').count()==0
  print('PASS actual offline',w,'four kinds, real SVG precise circle KKT cert, independently generated points, displayed values, stale/invalid')
