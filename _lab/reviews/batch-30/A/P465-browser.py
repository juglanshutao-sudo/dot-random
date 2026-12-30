import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P465-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for d,n in [(.1,1),(.9,128),(.5,64),(.3164,97),(.25,4)]:
            for id,v in [('d',d),('n',n)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#rows tr').count()==0
            pg.locator('#solve').click();z=M.stats(d,n)
            actual=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            assert len(actual)==2
            for i,row in enumerate(actual):
                for s,k in zip(row[1:],('near','far','overshoot')):
                    assert math.isclose(float(s),z['rows'][i][k],rel_tol=6e-5,abs_tol=2e-10)
            plots=pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))')
            assert len(plots)==2
            for i,pts in enumerate(plots):
                points=[tuple(map(float,q.split(','))) for q in pts.split()]
                assert len(points)==1025
                ix=(0,1,127,511,512,800,1024);x=[j/1024-.5 for j in ix];want=M.curves(d,n,x)[i]
                for j,a in zip(ix,want):
                    X,Y=points[j];assert abs(X-(65+(j/1024)*495))<1e-10 and abs(Y-(240-(a+.25)*190/1.5))<1e-9
                assert all(64.99<=X<=560.01 and 49.99<=Y<=240.01 for X,Y in points)
            fit(pg,width)
        pg.locator('#n').fill('129');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
        pg.locator('#reset').click();assert pg.locator('#rows tr').count()==2
        pg.locator('#high').click();assert pg.locator('#n').input_value()=='128'
        pg.locator('#low').click();assert pg.locator('#n').input_value()=='4'
    print('PASS',sha(p),width,'5 live cases MAE/overshoot and actual plot coordinates, low/high/reset/stale/invalid, no errors/network/overflow')
