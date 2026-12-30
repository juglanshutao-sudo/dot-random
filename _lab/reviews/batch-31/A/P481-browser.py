import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P481-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for r,z,s in [(100,.001,1),(.1,1000,1000),(1,.7,10),(1,.71,10),(10,1,50)]:
            for id,v in [('r',r),('z',z),('sigma',s)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#rows tr').count()
            pg.locator('#solve').click();a=M.oracle(r,z,s)
            m=pg.locator('#metrics b').all_inner_texts()
            assert all(math.isclose(float(x),a[k],rel_tol=.0006,abs_tol=0) for x,k in zip(m,('Ex','q','Q','exact')))
            actual=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            for row,k,err in zip(actual,('Ex','Ep','Epoint'),(0,a['ep'],a['ec'])):
                assert math.isclose(float(row[1]),a[k],rel_tol=.0006)
                assert math.isclose(float(row[2]),err,rel_tol=.0006,abs_tol=1e-14)
            curves=pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))')
            assert len(curves)==2
            for k,pts in zip(('ep','ec'),curves):
                points=[tuple(map(float,v.split(','))) for v in pts.split()]
                assert len(points)==361
                assert all(67.99<=X<=578.01 and 54.99<=Y<=235.01 for X,Y in points)
                for i in (0,1,101,200,360):
                    q=10**(-5+i/40);v=M.oracle(1,q,1)[k];X,Y=points[i]
                    assert abs(X-(68+(math.log10(q)+5)*510/9))<1e-8
                    assert abs(Y-(235-(math.log10(max(1e-10,v))+10)*180/20))<1e-6
            fit(pg,width)
        pg.locator('#sigma').fill('0');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
        for id in ('reset','near','far'):pg.locator('#'+id).click();assert pg.locator('#rows tr').count()==3
    print('PASS',sha(p),width,'five independent live numeric cases, SI field/charge and errors, curve coordinates, controls and invalid/stale, offline')
