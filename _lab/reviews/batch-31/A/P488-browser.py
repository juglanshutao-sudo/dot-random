import sys,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P488-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for vals,R in [([90,0,0,0,0,90],1),([32,20,33,21,32,22],1000),([-20,-60,35,60,55,-120],.1),([0,0,0,120,1,-120],3)]:
            for id,v in zip(('a1','a2','b1','b2','c1','c2','radius'),[*vals,R]):
                pg.locator('#'+id).fill(str(v));assert not pg.locator('#figure svg').count()
            pg.locator('#run').click();a=M.oracle(vals,R)
            metrics=pg.locator('#result .metric b').all_inner_texts()
            for v,k in zip(metrics,('area','chord','ex')):assert math.isclose(float(v),a[k],rel_tol=6e-7,abs_tol=1e-12)
            assert abs(float(metrics[3].strip('%'))-100*a['chord']/a['area'])<=.0005001
            rows=pg.locator('#result tbody tr').evaluate_all('(xs)=>xs.map(e=>[...e.cells].map(c=>c.textContent))')
            assert len(rows)==3
            for i,row in enumerate(rows):assert abs(float(row[1])-math.degrees(a['angles'][i]))<=.000005001 and math.isclose(float(row[2]),a['sides'][i]*R,rel_tol=6e-7)
            svg=pg.locator('#figure svg')
            polys=svg.locator('polygon').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))')
            arc,chord=[[tuple(map(float,x.split(','))) for x in s.split()] for s in polys]
            assert len(arc)==195 and len(chord)==3
            for i in range(3):
                assert math.dist(arc[65*i],chord[i])<1e-9 and math.dist(arc[65*i+64],chord[(i+1)%3])<1e-9
                assert abs(math.dist(chord[i],chord[(i+1)%3])-332*math.sin(a['sides'][i]/2))<1e-8
            assert all(math.hypot(x-200,y-200)<=166.000001 for x,y in arc)
            fit(pg,width)
        for id,v in zip(('a1','a2','b1','b2','c1','c2'),(0,0,0,90,0,-90)):pg.locator('#'+id).fill(str(v))
        pg.locator('#run').click();assert '退化' in pg.locator('#status').inner_text() and not pg.locator('#figure svg').count()
        pg.locator('[data-preset="90,0,0,0,0,90"]').click();assert pg.locator('#figure svg').count()==1
    print('PASS',sha(p),width,'four independent live spherical triangles including >hemisphere-segment excess and tiny area, all numeric/arc chord projected lengths/control/degenerate, offline')
