from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P695-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for n,k,r in [(16,0,4),(32,2,3),(64,3,1)]:
            for key,v in [('n',n),('kind',k),('r',r)]:pg.locator('#'+key).select_option(str(v))
            a=m.field(n,k);g,b,w,s=m.ref(a,r);e=abs(g-b)
            with pg.expect_download()as dl:pg.locator('#export').click()
            z=list(csv.DictReader(open(dl.value.path())))[0]
            assert max(abs(float(z[x])-y)for x,y in [('variance',r*(r+1)),('mae',e.mean()),('max',e.max()),('mse',np.mean(e*e))])<1e-10
            for name,v in [('orig',a),('g',g),('b',b),('e',10*e)]:
                actual=np.array(pg.locator('#'+name).evaluate('(c)=>[...c.getContext("2d").getImageData(0,0,c.width,c.height).data]')).reshape(-1,4)
                expected=np.floor(np.clip(v.ravel(),0,1)*255+.5)
                assert np.max(abs(actual[:,:3]-expected[:,None]))<=1 and np.all(actual[:,3]==255)
        print('PASS actual offline',width,'3 settings, all four Canvas pixel arrays and actual CSV')
