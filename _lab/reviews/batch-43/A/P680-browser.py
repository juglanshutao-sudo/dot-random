from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P680-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for kind in ['acute','obtuse','right','eq']:
            pg.locator('[data-p='+kind+']').click();points=np.array([[float(pg.locator(f'#{k}{i}').input_value())for k in ['x','y']]for i in range(3)])
            e=m.ref(points);bound=np.vstack([points,e['points'],e['O'],e['H'],e['N']-e['R']/2,e['N']+e['R']/2])
            lo=bound.min(0);hi=bound.max(0);scale=min(365/(hi[0]-lo[0]),345/(hi[1]-lo[1]))
            screen=lambda p:np.array([220,210])+(np.array(p)-(lo+hi)/2)*np.array([scale,-scale])
            cs=pg.locator('#plot circle').evaluate_all('(els)=>els.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy"),+e.getAttribute("r")])')
            assert np.max(abs(np.array(cs[0])-[*screen(e['N']),e['R']*scale/2]))<1e-8
            for i in range(3):
                actual=np.array(cs[1+i*4:5+i*4])
                expected=np.array([[*screen(a),5]for a in [points[i],e['m'][i],e['f'][i],e['e'][i]]])
                assert np.max(abs(actual-expected))<1e-8
            if kind=='eq':assert '不唯一' in pg.locator('#status').inner_text()
        pg.locator('[data-p=flat]').click();assert '共线' in pg.locator('#status').inner_text() and not pg.locator('#plot circle').count()
        pg.locator('[data-p=acute]').click();pg.locator('#x0').fill('21');assert '有效' in pg.locator('#status').inner_text() and not pg.locator('#plot circle').count()
        pg.locator('#x0').fill('-3.1');assert pg.locator('#plot circle').count()>0
        print('PASS actual offline',width,'4 presets all 12 SVG points/circle, eq/degenerate/bounds/recovery')
