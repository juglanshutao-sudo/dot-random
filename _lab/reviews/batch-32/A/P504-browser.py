import sys,math,cmath,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P504-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for args in [(0,0,1,2,0),(-1.4,0,.8,1,10),(.5,.3,1,-2,45),(1.0001,0,1,-1,20)]:
            for id,v in zip(('cx','cy','r','k','start'),args):
                pg.locator('#'+id).fill(str(v));assert not pg.locator('#grid svg').count()
            pg.locator('#run').click();assert pg.locator('#grid svg').count()==2
            for v in ('Home','End','ArrowLeft'):
                pg.locator('#t').press(v);t=float(pg.locator('#t').input_value())/1000;a=M.oracle(*args,t)
                m=pg.locator('#grid article').first.locator('.metrics span').all_inner_texts();cx,cy,r,k,start=args
                wind=k if math.hypot(cx,cy)<r else 0
                assert m[0]==f'绕数 {wind}' and math.isclose(float(m[1].split()[1]),abs(math.hypot(cx,cy)-r),rel_tol=.00006)
                assert abs(float(m[2].split()[1])-2*math.pi*wind)<=.0000005001
                v=pg.locator('#grid article').nth(1).locator('.metrics span').all_inner_texts()
                assert abs(float(v[0].split()[1])-a['real'])<=.000005001 and abs(float(v[2].split()[1])-a['cont'])<=.000005001
                assert abs(cmath.exp(1j*float(v[1].split()[1]))-cmath.exp(1j*a['principal']))<=.000005001
                if abs(abs(a['principal'])-math.pi)>1e-12:assert int(v[3].split('×')[1])==a['branch']
                s=163/max(1,math.hypot(cx,cy)+r);C=pg.locator('#grid svg').first.locator('circle').last
                assert abs(float(C.get_attribute('cx'))-(200+s*a['x']))<1e-8 and abs(float(C.get_attribute('cy'))-(200-s*a['y']))<1e-8
                # Phase graph markers x synchronized to same time; principal path never joins jumps.
                svg=pg.locator('#grid svg').nth(1);curves=svg.locator('path').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("d"))');assert len(curves)==7
                continuous=curves[4];principal=curves[5]
                assert continuous.count('M')==1 and continuous.count('L')==800
                assert principal.count('M')+principal.count('L')==801
                for j in (0,1):assert abs(float(svg.locator('circle').nth(j).get_attribute('cx'))-(48+325*t))<1e-8
                fit(pg,width)
        pg.locator('#cx').fill('1');pg.locator('#cy').fill('0');pg.locator('#r').fill('1');pg.locator('#run').click();assert pg.locator('#t').is_disabled() and not pg.locator('#grid svg').count()
        pg.locator('[data-preset="0,0,1,2,0"]').click();assert pg.locator('#grid svg').count()==2
    print('PASS',sha(p),width,'4 actual positive/negative/negative-cut and near-boundary paths keyboard seek, independent log/phase/winding, complex point/graph marker and jump segmentation, invalid/preset, offline')
