from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv,gzip
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P679-independent.py'))).load_module()
raw=json.load(gzip.open(m.p/'evidence/raw.json.gz'))
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for kind,n,k in [(0,8,4),(2,16,8),(3,32,1024)]:
            pg.locator('#n').select_option(str(n)); pg.locator('#kind').select_option(str(kind))
            pg.locator('#k').evaluate('(e,k)=>{e.value=k;e.dispatchEvent(new Event("input",{bubbles:true}))}',k)
            assert pg.locator('#budget').inner_text()==f'{k}/{n*n}'
            with pg.expect_download()as dl:pg.locator('#export').click()
            cs=list(csv.DictReader(open(dl.value.path())))
            for method,row in zip(('dct','haar'),cs):
                z=next(r for r in raw if (r['n'],r['kind'],r['k'],r['t'])==(n,kind,k,method))
                _,expected=m.check(z,m.reference_field(n,kind))
                for key in ('mae','mse','energy'):assert abs(float(row[key])-z[key])<1e-10
                got=np.array(pg.locator('#'+method).evaluate('(c)=>[...c.getContext("2d").getImageData(0,0,c.width,c.height).data]')).reshape(-1,4)
                e=np.clip(np.floor(expected.ravel()*255+.5),0,255)
                assert np.max(abs(got[:,:3]-e[:,None]))<=1 and np.all(got[:,3]==255)
        print('PASS native offline',width,'3 transforms each both methods, CSV and actual full canvas pixel checks')
