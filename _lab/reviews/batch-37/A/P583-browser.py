from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P583-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,r in [(8,.8),(12,1.2),(16,1)]:
   pg.locator('#n').select_option(str(n));pg.locator('#r').select_option(str(r).lstrip('0'));assert pg.locator('#obj').is_disabled() and pg.locator('#metrics b').count()==0
   pg.locator('#run').click()
   with pg.expect_download() as dl:pg.locator('#obj').click()
   verts=[];faces=[]
   for line in dl.value.path().read_text().splitlines():
    if line.startswith('v '):verts.append(list(map(float,line.split()[1:])))
    if line.startswith('f '):faces.append([int(i)-1 for i in line.split()[1:]])
   assert len(verts)==3*len(faces)
   tris=np.array(verts)[np.array(faces)];v,k,e,d=R.check(n,r,tris)
   vals=pg.locator('#metrics b').all_inner_texts();truth=4*math.pi*r**3/3
   assert int(vals[0])==k and int(vals[1])==6*n**3 and np.allclose(list(map(float,vals[2:4])),[v,truth],rtol=0,atol=5.1e-8) and abs(float(vals[4].rstrip('%'))-100*(v/truth-1))<=.000051
   before=pg.locator('#mesh').evaluate('e=>e.toDataURL()');pg.locator('#angle').fill('71' if pg.locator('#angle').input_value()!='71' else '15');after=pg.locator('#mesh').evaluate('e=>e.toDataURL()');assert before!=after
  print('PASS actual offline',w,'three real mesh exports OBJ independently checked topology/volume/metrics; actual canvas rotation, stale invalidation')
