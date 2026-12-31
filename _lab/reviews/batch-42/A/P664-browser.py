from common import *
from importlib.machinery import SourceFileLoader
import re,numpy as np
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P664-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for mode,(a,b,c,d) in enumerate(m.modes):
            pg.locator('#mode').select_option(str(mode));x=(a+b)/2+.1;y=(c+d)/2+.05
            pg.locator('#x').fill(str(x));pg.locator('#y').fill(str(y));assert not pg.locator('#metrics').inner_text()
            pg.locator('#run').click();z,twins,arg,scale,jac=m.ref(x,y,a,b,c,d)
            vals=pg.locator('#metrics b').all_inner_texts()
            assert np.max(abs(np.array([float(q) for q in re.findall(r'[-+]?\d+\.\d+',vals[0])])-z))<1e-6
            assert abs(float(vals[1].split()[0])-arg)<1e-6 and abs(float(vals[2])-scale)<1e-6 and abs(float(vals[3])-jac)<1e-6
            assert len(pg.locator('#z circle').all())==len(twins)
            paths=pg.locator('#w path[fill="none"]').evaluate_all('(els)=>els.map(e=>e.getAttribute("d"))');assert len(paths)==18
            wscale=175/m.math.exp(b)
            for i in range(9):
                u=a+(b-a)*i/8;v=c+(d-c)*i/8
                for j,(path,points)in enumerate([(paths[2*i],[(u,c+(d-c)*k/240)for k in range(241)]),(paths[2*i+1],[(a+(b-a)*k/80,v)for k in range(81)])]):
                    actual=np.array([[float(n)for n in q.split()]for q in re.findall(r'[ML]([^ML]+)',path)])
                    expected=np.array([[235+wscale*m.cmath.exp(complex(*p)).real,210-wscale*m.cmath.exp(complex(*p)).imag]for p in points])
                    assert np.max(abs(actual-expected))<=.000501
        pg.locator('#x').fill('2');pg.locator('#run').click();assert not pg.locator('#metrics').inner_text() and '必须' in pg.locator('#status').inner_text()
        pg.locator('#twin').click();assert pg.locator('#z circle').count()==2
        print('PASS actual offline',width,'4 modes all 18 map paths, metrics, invalid input, twins')
