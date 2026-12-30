import sys,math
from pathlib import Path
from scipy.special import ellipe
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P433-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in (320,1440):
    with page_at(p,w) as pg:
        for a,q,n in [(.01,.001,8),(10000,.001,4096),(2,1,8),(3,.999999999,4096),(5,.25,64)]:
            for id,v in [('a',a),('q',q),('n',n)]: pg.locator('#'+id).fill(str(v));assert pg.locator('#rows tr').count()==0
            pg.locator('#solve').click()
            ref,approx=M.independent(a,q,n)
            assert math.isclose(float(pg.locator('#ref').inner_text()),ref,rel_tol=1e-9)
            assert pg.locator('#rows tr').count()==4
            for i,x in enumerate(approx):
                r=pg.locator('#rows tr').nth(i)
                assert math.isclose(float(r.locator('td').nth(1).inner_text()),x,rel_tol=1e-9)
                signed=float(r.locator('td').nth(2).inner_text().strip('%'))/100
                assert math.isclose(signed,(x-ref)/ref,rel_tol=.001,abs_tol=1e-11)
            el=pg.locator('#diagram ellipse')
            assert math.isclose(float(el.get_attribute('ry'))/float(el.get_attribute('rx')),q,rel_tol=1e-12)
            pts=pg.locator('#diagram polygon').get_attribute('points').split()
            assert len(pts)==min(n*4,128)
            fit(pg,w)
        pg.locator('#n').fill('4095');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
        pg.locator('#reset').click();assert pg.locator('#rows tr').count()==4
        assert pg.locator('#chart polyline').count()==4
    print('PASS',sha(p),w,'5 live ellipse cases independently checked values/errors/figure, stale invalid/reset, chart')
