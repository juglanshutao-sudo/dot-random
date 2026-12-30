import sys,math,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P456-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for n,r0,ratio in [(1,1,1.1),(6,100,20),(3,10,8),(2,1.75,12.3)]:
            for id,v in [('turns',n),('r0',r0),('ratio',ratio)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#grid svg').count()==0 and pg.locator('#point').is_disabled()
            pg.locator('#go').click()
            rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            assert len(rows)==n+1
            for i,row in enumerate(rows):
                assert int(row[0])==i
                for j,typ in enumerate(('a','l'),1):
                    assert abs(float(row[j])-M.oracle(n,r0,ratio,typ,i*2*math.pi)['r'])<=.000500001
            for k in ('Home','End','ArrowLeft'):
                pg.locator('#point').press(k);v=float(pg.locator('#point').input_value());t=n*2*math.pi*v/100
                for i,typ in enumerate(('a','l')):
                    a=pg.locator('#grid article').nth(i);z=M.oracle(n,r0,ratio,typ,t)
                    metrics=a.locator('.metric span').all_inner_texts();assert abs(float(metrics[1].split()[-1])-M.length(n,r0,ratio,typ))<=.000500001
                    assert abs(float(metrics[2].split()[-1])-z['r'])<=.000500001
                    assert abs(float(metrics[3].split()[-1].strip('°'))-z['angle'])<=.005000001
                    svg=a.locator('svg');paths=svg.locator('path').last.get_attribute('d');pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[ML]([^ ]+)',paths)]
                    assert len(pts)==721
                    for ix in (0,1,100,333,720):
                        u=M.oracle(n,r0,ratio,typ,n*2*math.pi*ix/720);scale=174/(r0*ratio)
                        assert abs(pts[ix][0]-(200+scale*u['x']))<=.000500001 and abs(pts[ix][1]-(200-scale*u['y']))<=.000500001
                    point=svg.locator('circle').last
                    assert abs(float(point.get_attribute('cx'))-(200+174/(r0*ratio)*z['x']))<1e-9
                    assert abs(float(point.get_attribute('cy'))-(200-174/(r0*ratio)*z['y']))<1e-9
                    line=svg.locator('line').last
                    dx=float(line.get_attribute('x2'))-float(line.get_attribute('x1'));dy=float(line.get_attribute('y2'))-float(line.get_attribute('y1'))
                    assert abs(dx*z['dy']+dy*z['dx'])<1e-7 and math.hypot(dx,dy)>63.999
                fit(pg,width)
        pg.locator('#ratio').fill('1');pg.locator('#go').click();assert pg.locator('#point').is_disabled() and pg.locator('#grid svg').count()==0
    print('PASS',sha(p),width,'four actual configurations, keyboard seeks, numerical lengths/per-turn radii/tangent angle/curve sampled coordinates and tangent direction, stale/invalid, offline')
