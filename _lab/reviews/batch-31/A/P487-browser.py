import sys,json
from pathlib import Path
import numpy as np
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P487-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for k in ('ramp','wave','sharp','spot','high','stripe'):
            for n in (5,9,17):
                pg.locator('#field').select_option(k);pg.locator('#n').select_option(str(n));a=M.oracle(k,n)
                rows=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
                assert len(rows)==2
                for r,typ in zip(rows,('linear','cubic')):
                    assert int(r[2])==a[typ]['over'] and int(r[3])==a[typ]['localOver']
                    assert abs(float(r[1])-a[typ]['mae'])<=.000000500001 and abs(float(r[4])-a[typ]['exc'])<=.000000500001
                pixels=pg.locator('canvas').evaluate_all('(xs)=>xs.map(c=>({n:c.width,h:c.height,data:Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data).filter((x,i)=>i%4===0)}))')
                for got,z,nn in zip(pixels,[a['g'],a['truth'],a['linear_values'],a['cubic_values']],[n,96,96,96]):
                    assert got['n']==got['h']==nn
                    v=np.clip(z.ravel(),0,1)*255;want=np.floor(v+.5);err=np.abs(np.array(got['data'])-want)
                    # A one-byte tie ambiguity allowed only at a true half-quantization boundary, not other pixels.
                    tie=np.abs(v-(np.floor(v)+.5))<1e-10
                    assert np.all((err==0)|((err==1)&tie))
                fit(pg,width)
        with pg.expect_download() as down:pg.locator('#csv').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),width,'all18 live cases all four actual canvas grayscale pixels (rounding boundary tolerance), every visible MAE/overshoot/excess and exact CSV, offline')
