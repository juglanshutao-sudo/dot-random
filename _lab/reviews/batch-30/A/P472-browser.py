import sys,math,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P472-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def points(path):return [tuple(map(float,x.split(','))) for x in re.findall(r'[ML]([^ML]+)',path)]
for width in (320,1440):
    with page_at(p,width) as pg:
        cases=[(1,1,0,1),(1,1,90,1),(6,4,45,1),(12,11,-180,2),(12,12,180,.2)]
        for fx,fy,ph,B in cases:
            for id,v in [('fx',fx),('fy',fy),('phase',ph),('amp',B)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#grid svg').count()==0 and pg.locator('#time').is_disabled()
            pg.locator('#run').click();assert pg.locator('#grid svg').count()==2
            for key in ('Home','End','ArrowLeft'):
                pg.locator('#time').press(key);u=float(pg.locator('#time').input_value())/100
                x,y,T,a,b=M.oracle(fx,fy,ph,B,u)
                metric=pg.locator('#grid article').first.locator('.metric span').all_inner_texts()
                assert metric[0]==f'约分频比 {a}:{b}' and abs(float(metric[1].split()[1])-T)<=.00000500001
                assert float(metric[2].split()[-1])<1e-12
                vals=pg.locator('#grid article').nth(1).locator('.metric span').all_inner_texts()
                assert abs(float(vals[0].split()[1])-T*u)<.00000500001
                assert abs(float(vals[1].split()[1])-x)<=.000050001 and abs(float(vals[2].split()[1])-y)<=.000050001
                xy=pg.locator('#grid svg').first;time=pg.locator('#grid svg').nth(1)
                scale=158/max(1,B)
                circle=xy.locator('circle')
                assert abs(float(circle.get_attribute('cx'))-(200+x*scale))<1e-9 and abs(float(circle.get_attribute('cy'))-(200-y*scale))<1e-9
                path=points(xy.locator('path').nth(1).get_attribute('d'))
                px=points(time.locator('path').nth(1).get_attribute('d'));py=points(time.locator('path').nth(2).get_attribute('d'))
                assert len(path)==len(px)==len(py)==961
                for j in (0,1,127,479,480,719,960):
                    sx,sy,*_=M.oracle(fx,fy,ph,B,j/960)
                    for got,want in [(path[j],(200+sx*scale,200-sy*scale)),(px[j],(40+330*j/960,105-57*sx)),(py[j],(40+330*j/960,285-57*sy/B))]:
                        assert all(abs(v-w)<=.000500001 for v,w in zip(got,want))
                for i,z in enumerate((105-57*x,285-57*y/B)):
                    c=time.locator('circle').nth(i);assert abs(float(c.get_attribute('cx'))-(40+330*u))<1e-9 and abs(float(c.get_attribute('cy'))-z)<1e-9
                fit(pg,width)
        pg.locator('#fx').fill('13');pg.locator('#run').click();assert pg.locator('#grid svg').count()==0 and pg.locator('#time').is_disabled()
        pg.locator('[data-preset="6,4,45,1"]').click();assert '3:2' in pg.locator('#grid').inner_text()
    print('PASS',sha(p),width,'five actual configurations/keyboard seek, period/ratio, time-XY marker and 3 sampled SVG paths synchronized, invalid/stale/preset, offline')
