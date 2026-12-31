from common import *
from importlib.machinery import SourceFileLoader
import math,re,numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P648-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k in [0,4,7,10]:
   if k==4:pg.locator('#historical').click()
   else:pg.locator('#k').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',k)
   n,lo,hi,g=R.ref(k);assert int(pg.locator('#metrics b').inner_text().split()[0])==n
   rows=pg.locator('#table tr').all()[1:];assert len(rows)==11 and rows[k].get_attribute('class')=='sel'
   for j,row in enumerate(rows):
    m,a,b,e=R.ref(j);q=list(map(float,row.locator('td').all_inner_texts()));assert q[0]==m and abs(q[1]-a)<.00000000051 and abs(q[2]-b)<.00000000051 and abs(q[3]-e)<=max(.00051*e,1e-13)
   polys=pg.locator('#plot polygon').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))');assert len(polys)==2
   for i,x in enumerate(polys):
    q=np.array([list(map(float,z.split(','))) for z in x.split()]);assert q.shape==(n,2);th=np.arange(n)*2*np.pi/n+(np.pi/n if i else 0);rad=164/(math.cos(math.pi/n) if i else 1)
    exp=np.column_stack((215+rad*np.cos(th),205-rad*np.sin(th)));assert np.allclose(q,exp,atol=.000501,rtol=0)
   assert pg.locator('#prev').is_disabled()==(k==0) and pg.locator('#next').is_disabled()==(k==10)
  pg.locator('#prev').click();assert pg.locator('#k').input_value()=='9';pg.locator('#next').click();assert pg.locator('#k').input_value()=='10'
  print('PASS actual offline',w,'4 doubling stages incl historical96/6144 polygons, all actual SVG vertices/table, next prev boundaries')
