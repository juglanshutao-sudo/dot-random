import sys,json,math,base64,io
from pathlib import Path
import numpy as np
from PIL import Image
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P520-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();palette=['#e4e7da','#286747','#c78440','#4a7ba5','#a06f9d','#608d73','#ad5f54','#85963e','#507891','#89684d','#637860']
colors=np.array([list(bytes.fromhex(c[1:])) for c in palette],np.uint8)
for width in (320,1440):
    with page_at(p,width) as pg:
        for q in M.P:
            pg.locator('#prime').select_option(str(q));d=pg.locator('#depth option').count();N=q**d
            a=M.tri(q,N);assert pg.locator('#canvas').evaluate('e=>e.height')==N
            data=pg.locator('#canvas').evaluate('e=>e.toDataURL()')
            im=np.array(Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))).convert('RGB'));expected=np.zeros((N,2*N,3),np.uint8);expected[:]=colors[0]
            for n,row in enumerate(a):
                for k,v in enumerate(row):expected[n,N-1-n+2*k:N+1-n+2*k]=colors[v]
            assert np.array_equal(im,expected)
            assert f'非零 {(q*(q+1)//2)**d}' in pg.locator('#summary').inner_text()
            for n,k in [(0,0),(N-1,(N-1)//2),(N-2,min(5,N-2))]:
                pg.locator('#n').fill(str(n));pg.locator('#k').fill(str(k));assert not pg.locator('#result').inner_text()
                pg.locator('#check').click();z=M.oracle(n,k,q);assert f"= {z['value']} ·" in pg.locator('#status').inner_text()
                rows=pg.locator('#result tbody tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>Number(c.textContent)))')
                assert rows==[[i,r['a'],r['b'],r['c']] for i,r in enumerate(z['digits'])]
                assert f'行非零数：{sum(v!=0 for v in a[n])}' in pg.locator('#result').inner_text()
            fit(pg,width)
        pg.locator('#k').fill('999');pg.locator('#check').click();assert not pg.locator('#result').inner_text()
        pg.locator('#prime').select_option('3')
        with pg.expect_download() as down:pg.locator('#png').click()
        assert Path(down.value.path()).read_bytes()==base64.b64decode(pg.locator('#canvas').evaluate('e=>e.toDataURL()').split(',')[1])
    print('PASS',sha(p),width,'5 actual max-depth canvases every pixel exact binomial residue/palette, 15 visible Lucas digits/row counts, invalid/PNG exact, offline')
