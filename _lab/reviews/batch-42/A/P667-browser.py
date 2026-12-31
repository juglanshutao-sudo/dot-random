from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P667-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for pat,s in [(0,8),(1,12),(2,64),(0,67)]:
            pg.locator('#pattern').select_option(str(pat));pg.locator('#size').select_option(str(s))
            pg.wait_for_function("['auto','pixelated'].every(id=>{let e=document.getElementById(id);return e.complete && e.naturalWidth===4})")
            captures=[]
            for mode in ['auto','pixelated']:
                l=pg.locator('#'+mode); assert l.evaluate('(e)=>getComputedStyle(e).imageRendering')==mode
                box=l.bounding_box(); assert box['width']==box['height']==s
                a=np.asarray(Image.open(io.BytesIO(l.screenshot())).convert('RGB'))
                print(width,pat,s,mode,'box',box,'capture',a.shape,'raw metrics',m.metrics(a,pat))
                yy,xx=np.where(np.any(a!=255,axis=2)); cropped=a[yy.min():yy.max()+1,xx.min():xx.max()+1]; print('crop proven pure-white exterior',cropped.shape,'extent', (yy.min(),yy.max(),xx.min(),xx.max()),'metrics',m.metrics(cropped,pat));a=cropped
                if s%4==0:
                    assert a.shape==(s,s,3)
                    if mode=='pixelated':assert np.array_equal(a,m.exact(pat,s))
                captures.append(a)
            if s in [8,12,64]:assert not np.array_equal(*captures)
            assert str(s)+'×'+str(s) in pg.locator('#status').inner_text()
        print('PASS actual offline',width,'4 settings on separately visible native images')
