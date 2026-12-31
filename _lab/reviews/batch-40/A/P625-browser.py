from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P625-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for Pe,N in [(0,16),(16,8),(100,8),(47.1,256)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("solve").click()}',dict(Pe=Pe,N=N))
   c,u,e=R.ref(Pe,N);v=pg.locator('#metrics b').all_inner_texts()
   assert np.allclose(list(map(float,v[:3])),[Pe/N,max(abs(c-e)),max(abs(u-e))],rtol=6e-5,atol=1e-11) and v[3]==('是' if np.any(np.diff(c)<-1e-10) else '否')
   for row in pg.locator('#rows tr').all_inner_texts():
    n,ph,ec,eu,non=row.split();a,b,q=R.ref(Pe,int(n));assert np.allclose([float(ph),float(ec),float(eu)],[Pe/int(n),max(abs(a-q)),max(abs(b-q))],rtol=6e-5,atol=1e-11)
   lo=min(0,c.min(),u.min());hi=max(1,c.max(),u.max());paths=pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))')
   assert len(paths)==3
   continuous=np.linspace(0,1,401);continuous=continuous if Pe==0 else np.expm1(Pe*continuous)/np.expm1(Pe)
   for path,a in zip(paths,[c,u,continuous]):
    x=np.array([list(map(float,q.split(','))) for q in path.split()]);assert np.allclose(lo+(245-x[:,1])*(hi-lo)/190,a,rtol=1e-10,atol=1e-10)
  pg.locator('#Pe').fill('101');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'4 inputs incl Pe=0/gridPe=2/unstable coarse/256 grid, actual all plotted nodes/table, stale/invalid/reset')
