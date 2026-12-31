from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P696-independent.py'))).load_module()
for width in (320,1440):
    with page_at(m.p,width) as pg:
        for v in ['1,1,1','1,-2,-0.5','2,-2,-0.25','1,2,-0.5','2,2,2']:
            pg.locator('[data-r="'+v+'"]').click();x=list(map(float,v.split(',')));pts,col,conc,parallel,P=m.ref(x)
            status=pg.locator('#status').inner_text();assert ('平行'if parallel else '三线共点'if conc else '三点共线'if col else '既不')in status
            bound=np.vstack([m.verts,pts,*([P]if P is not None else [])]);lo=bound.min(0);hi=bound.max(0);scale=min(350/(hi[0]-lo[0]),340/(hi[1]-lo[1]))
            expected=[]
            for i in range(3):expected.extend([m.verts[i],pts[i]])
            if P is not None:expected.append(P)
            expected=np.array([220,210])+(np.array(expected)-(lo+hi)/2)*np.array([scale,-scale])
            got=pg.locator('#plot circle').evaluate_all('(els)=>els.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
            assert np.max(abs(expected-np.array(got)))<1e-8
        pg.locator('#r').fill('2');pg.locator('#s').fill('3');pg.locator('#ceva').click();assert '三线共点' in pg.locator('#status').inner_text()
        pg.locator('#men').click();assert '三点共线' in pg.locator('#status').inner_text()
        pg.locator('#r').fill('-1');assert '退化' in pg.locator('#status').inner_text() and not pg.locator('#plot circle').count()
        print('PASS actual offline',width,'all five presets SVG exact, auto +/−1, invalid clears')
