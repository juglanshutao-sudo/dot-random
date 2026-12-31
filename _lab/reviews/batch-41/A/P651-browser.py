from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P651-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  maxerr=0
  for a,pal in [(.25,2),(.5,0),(.75,1),(1,2)]:
   pg.locator('#alpha').select_option(str(a));pg.locator('#palette').select_option(str(pal));rows=pg.locator('#rows tr').all();assert len(rows)==4
   for mode in ['group','child']:
    q=pg.locator('#'+mode);op=q.evaluate('e=>[getComputedStyle(e.querySelector(".container")).opacity,getComputedStyle(e.querySelector(".a")).opacity,getComputedStyle(e.querySelector(".b")).opacity]')
    assert list(map(float,op))==([a,1,1] if mode=='group' else [1,a,a])
    im=np.array(Image.open(io.BytesIO(q.screenshot())).convert('RGB'))
    for i,(z,(x,y)) in enumerate(zip(R.zones,[(4,4),(40,40),(110,40),(185,40)])):
     ref=R.ref(a,pal,mode,z);actual=im[y-1:y+2,x-1:x+2].astype(int);err=np.max(abs(actual-ref));assert err<=3,(w,a,pal,mode,z,actual,ref);maxerr=max(maxerr,err)
     assert list(map(int,rows[i].locator('td').all_inner_texts()[1 if mode=='group' else 2].split(',')))==ref
  print('PASS actual offline',w,'4 settings, 32 zone samples ×3×3 from separate native group/child panels, table/computed opacity, max error',maxerr)
