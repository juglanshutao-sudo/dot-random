from common import *
from importlib.machinery import SourceFileLoader
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P657-independent.py'))).load_module()
for width in [320,1440]:
    with page_at(m.p,width) as pg:
        for a,N in [(0,16),(42.7,64),(179.5,256)]:
            pg.locator('#a').fill(str(a));pg.locator('#N').select_option(str(N));assert not pg.locator('#metrics').inner_text()
            pg.locator('#solve').click();e,true=m.ref(a,N);fine,_=m.ref(a,4096)
            values=list(map(float,pg.locator('#metrics b').all_inner_texts()))
            expected=[e['exact'],fine['exact'],100*(fine['exact']-1)/fine['exact'],100*(fine['exact']-fine['s6'])/fine['exact']]
            assert all(abs(x-y)<=1e-5*max(abs(y),1) for x,y in zip(values,expected)),(a,values,expected)
            lines=pg.locator('#chart polyline').evaluate_all("(els)=>els.map(e=>e.getAttribute('points').split(' ').map(x=>x.split(',').map(Number)))")
            _,maximum=m.ref(179.5,4096); assert len(lines)==5 and all(len(l)==181 for l in lines)
            for i in [0,10,77,179,180]:
                q,_=m.ref(179.5*i/180,4096)
                for j,key in enumerate(['exact','s0','s2','s4','s6']):
                    x,y=lines[j][i];assert abs(x-(60+520*i/180))<1e-6;assert abs(y-(245-190*(q[key]-1)/(maximum-1)))<1e-5
        pg.locator('#a').fill('180');pg.locator('#solve').click(); assert not pg.locator('#metrics').inner_text() and '超范围' in pg.locator('#status').inner_text()
        pg.locator('#reset').click();assert pg.locator('#a').input_value()=='90' and len(pg.locator('#metrics b').all_inner_texts())==4
        print('PASS offline actual',width,'3 cases, SVG points, outside-domain stale clearing/reset')
