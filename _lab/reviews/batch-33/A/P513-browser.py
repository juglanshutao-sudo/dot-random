import sys,math
from pathlib import Path
import numpy as np
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P513-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        pg.set_default_timeout(120000)
        for z,mu,f,d,r in [(.02,.02,.7,0,.7),(.2,.2,1.3,.3,1.6),(.05,.1,1,0,1),(.05,.1,.8,.1,1),(.05,.1,1,.1,.4)]:
            pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#rows tr").length)throw Error("stale");document.getElementById("solve").click()}',dict(z1=z,mu=mu,f=f,z2=d,r=r));a=M.sweep(z,mu,f,d);b=M.sweep(z,mu,1,d);c=M.sweep(z,mu,f,0)
            v,base=M.response(z,mu,f,d,r);assert pg.locator('#rows tr').count()==4
            expected=[abs(v[0]),abs(v[1]),a['peak'],a['peak']/a['base']]
            for s,q in zip(pg.locator('#metrics b').all_inner_texts(),expected):assert math.isclose(float(s),q,rel_tol=.00006,abs_tol=1e-12)
            rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            barepeak=float(a['bare'].max());barer=.4+.002*int(a['bare'].argmax())
            expected=[(base,barepeak,barer),(abs(v[0]),a['peak'],a['peakR']),(abs(M.response(z,mu,1,d,r)[0][0]),b['peak'],b['peakR']),(abs(M.response(z,mu,f,0,r)[0][0]),c['peak'],c['peakR'])]
            for row,e in zip(rows,expected):
                for s,q in zip(row[1:],e):assert math.isclose(float(s),q,rel_tol=.00006,abs_tol=1e-12)
            traces=pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))')
            data=[a['bare'],a['samples'],b['samples'],c['samples']];mx=math.ceil(max(float(q.max()) for q in data)*1.05)
            for pts,q in zip(traces,data):
                P=[tuple(map(float,s.split(','))) for s in pts.split()];assert len(P)==601
                for i in (0,1,100,300,500,600):
                    x,y=P[i];assert abs(x-(65+i*505/600))<1e-8 and abs(y-(235-183*q[i]/mx))<1e-8
                assert all(64.99<=x<=570.01 and 51.99<=y<=235.01 for x,y in P)
            fit(pg,width)
        pg.evaluate('()=>{let x=document.getElementById("z1");x.value="0";x.dispatchEvent(new Event("input"));document.getElementById("solve").click()}');assert not pg.locator('#rows tr').count()
        for id in ('reset','undamped','detuned'):pg.evaluate('id=>document.getElementById(id).click()',id);assert pg.locator('#rows tr').count()==4
    print('PASS',sha(p),width,'five live cases, all four response rows and sampled actual curve coordinates, zero-damping antiresonance and axis bounds, control/invalid/stale, offline')
