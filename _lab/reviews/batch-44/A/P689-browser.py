from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P689-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for q,n in [(0,8),(3.83170597,16),(16,128)]:
            pg.locator('#q').fill(str(q));pg.locator('#n').select_option(str(n));assert not pg.locator('#metrics').inner_text()
            pg.locator('#solve').click();e=m.ref(q,n);values=np.array(list(map(float,pg.locator('#metrics b').all_inner_texts())))
            assert np.allclose(values,[e['a'],e['b'],e['I'],abs(e['I']-e['J'])],rtol=6e-5,atol=5e-11)
            paths=pg.locator('#chart polyline').evaluate_all("(els)=>els.map(e=>e.getAttribute('points').split(' ').map(q=>q.split(',').map(Number)))")
            for i,key in enumerate(('a','b')):
                expected=np.array([[55+525*j/160,245-190*abs(m.ref(j/10,n)[key])]for j in range(161)])
                assert np.max(abs(np.array(paths[i])-expected))<1e-8
        pg.locator('#q').fill('17');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and not pg.locator('#metrics').inner_text()
        pg.locator('#reset').click();assert pg.locator('#q').input_value()=='3.8'
        print('PASS actual offline',width,'3 settings, signed/near-zero metrics, all curve points, invalid/reset')
