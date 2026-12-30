from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P577-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for N,m,r,steps in [(15,1,.05,1),(63,63,20,23),(31,17,5,12),(15,15,2.5,24)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("solve").click()}',dict(N=N,m=m,r=r,steps=steps))
   z,b,c,d,proj=R.ref(N,m,r,steps);vals=pg.locator('#metrics b').all_inner_texts()
   assert np.allclose(list(map(float,vals[:3])),[z,b,c],rtol=6e-5,atol=1e-12);assert vals[3]==('是' if c<0 else '否')
   rows=pg.locator('#rows tr').all_inner_texts()
   for i,row in enumerate(rows):
    vs=list(map(float,row.split()[1:]));expected=[[b,c,np.exp(-z)][i],proj[i][-1],np.max(abs(d[i][-1]-d[2][-1]))]
    # numerical near-zero eigensolver components not true residuals; absolute tolerance
    assert np.allclose(vs,expected,rtol=6e-5,atol=1e-10),(vs,expected)
   for k,key in enumerate(['chart','profile']):
    paths=pg.locator('#'+key+' polyline').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))');assert len(paths)==3
    for i,path in enumerate(paths):
     xy=np.array([list(map(float,s.split(','))) for s in path.split()]);expect=proj[i] if k==0 else np.r_[0,d[i][-1],0]
     assert np.allclose((146-xy[:,1])/92,expect,atol=1e-10,rtol=1e-10)
  pg.locator('#m').fill('99');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'four parameters including high-mode flips, both SVG plots all samples, table, stale invalid reset')
