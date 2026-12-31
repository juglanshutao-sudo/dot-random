from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P663-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for deg,w,noise,seed in [(0,1.5,0,7),(20,.6,2,19),(75,1.5,8,7)]:
            for name,val in [('deg',deg),('width',w),('noise',noise),('seed',seed)]:
                opts=pg.locator('#'+name+' option').evaluate_all('(e)=>e.map(x=>x.value)'); pg.locator('#'+name).select_option(next(x for x in opts if float(x)==val))
            assert pg.locator('#csv').is_disabled() and pg.locator('#orig').evaluate('(c)=>c.width')==1
            pg.locator('#run').click();a,d,out=m.ref(deg,w,noise,seed)
            with pg.expect_download() as dl:pg.locator('#csv').click()
            raw=np.asarray([[float(x)for x in row]for row in list(csv.reader(open(dl.value.path())))[1:]])
            expected=np.column_stack([out[0],out[1][:,1:]]);assert np.max(abs(raw-expected))<1e-10
            for name,arr in zip(['s','h'],out):
                rgba=np.asarray(pg.locator('#'+name).evaluate('(c)=>[...c.getContext("2d").getImageData(0,0,40,40).data]')).reshape(-1,4)
                colors=np.tile([219,227,211,255],(1600,1)); t=np.minimum(1,arr[:,3]/30);colors[arr[:,0].astype(int),:3]=np.rint(np.column_stack([40+200*t,130-70*t,190-145*t]))
                assert np.max(abs(rgba-colors))<=1
        print('PASS offline native',width,'3 user choices, actual CSV and both all canvas pixels, stale')
