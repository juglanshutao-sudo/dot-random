from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P673-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for x,tol in [(.01,.1),(.731,2.7),(20,10)]:
            pg.locator('#x').fill(str(x));pg.locator('#tol').fill(str(tol));assert not pg.locator('#metrics').inner_text()
            pg.locator('#solve').click();e=m.ref(x);vals=list(map(float,pg.locator('#metrics b').all_inner_texts()))
            assert np.max(abs(np.array(vals)-[e['w'],e['cp'],e['cg'],e['cg']/e['cp']]))<1e-4
            rows=pg.locator('#rows tr').evaluate_all('(els)=>els.map(r=>[...r.cells].slice(1).map(c=>+c.textContent))')
            assert np.allclose(rows,[[e['shP']*100,e['shG']*100],[e['dpP']*100,e['dpG']*100]],rtol=6e-5,atol=1e-8)
            ss=[m.ref(.01*2000**(i/80))for i in range(81)]
            s=sum(max(r['shP'],r['shG'])*100<=tol for r in ss);d=sum(max(r['dpP'],r['dpG'])*100<=tol for r in ss)
            txt=pg.locator('#summary').inner_text();assert f'浅水 {s}/81' in txt and f'深水 {d}/81' in txt
            paths=pg.locator('#chart polyline').evaluate_all("(els)=>els.map(e=>e.getAttribute('points').split(' ').map(q=>q.split(',').map(Number)))")
            for k,key in enumerate(('cp','cg')):
                expected=np.array([[60+520*i/80,245-190*r[key]/1.1]for i,r in enumerate(ss)])
                assert np.max(abs(np.array(paths[k])-expected))<1e-8
        pg.locator('#x').fill('21');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and not pg.locator('#metrics').inner_text()
        pg.locator('#reset').click();assert pg.locator('#x').input_value()=='1'
        print('PASS offline actual',width,'3 settings, all points, errors, grid thresholds, invalid/reset')
