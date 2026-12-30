from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P568-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for x,m in [([-2,0,1,3],[0,1,1,0]),([5,1,3,4],[1,2,0,1]),([-4.2,1.3,-.8,2.6],[2.3,-.2,.9,-.4]),([0,1,2,3],[0,1,1,1e-9])]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("run").click()}',dict(zip('ABCDabcd',x+m)))
   e=R.ref(x,m);vals=pg.locator('#metrics b').all_inner_texts()
   assert len(vals)==5
   for a,b in zip(vals,[e['original'],e['homogeneous'],e['affine'],0,e['det']]):
    if b is None:assert a=='屏蔽'
    else:assert math.isclose(float(a),float(b),abs_tol=1e-9,rel_tol=6e-8)
   assert pg.locator('#plot circle').count()==4+sum(a is not None for a in e['y'])
   rows=pg.locator('#table tr').all()[1:];assert len(rows)==4
   for tr,h,y in zip(rows,e['h'],e['y']):
    a=tr.locator('td').all_inner_texts();nums=list(map(float,re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[-+]\d+)?',a[2])));assert np.allclose(nums,[float(q) for q in h],rtol=6e-8,atol=1e-10)
    if y is None:assert a[3]=='屏蔽'
    else:assert math.isclose(float(a[3]),float(y),abs_tol=1e-9,rel_tol=6e-8)
  pg.locator('#pole').click();assert '极点' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();assert '已计算' in pg.locator('#status').inner_text()
  pg.locator('#A').fill('0');pg.locator('#run').click();assert '无效输入' in pg.locator('#status').inner_text() and pg.locator('#plot circle').count()==0
  print('PASS actual offline',w,'4 inputs including exact/near pole, signed reordered points, all metrics/table/circles, presets/reject/stale')
