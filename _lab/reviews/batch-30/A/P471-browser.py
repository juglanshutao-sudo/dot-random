import sys,json,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P471-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();R=json.loads((p/'evidence/raw.json').read_text())
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,r in enumerate(R):
            n=(16,32,64,128)[i%4];pg.locator('#case').select_option(str(i));pg.locator('#n').select_option(str(n))
            exact,h=M.intersection(r['A'],r['B'])
            vals=pg.locator('#grid article').first.locator('.metric span').all_inner_texts();assert abs(float(vals[0].split()[-1])-exact)<=.000000500001
            actual=pg.locator('#rows tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
            for k,row in zip((16,32,64,128),actual):
                count=sum(M.raster(r['A'],r['B'],k))
                assert int(row[0])==k and int(row[1])==count
                area=count/(k*k)
                assert abs(float(row[2])-area)<=.000000500001 and abs(float(row[3])-abs(area-exact))<=.000000500001
            canvas=pg.locator('canvas').evaluate("""(c,n)=>{let ctx=c.getContext('2d'),d=ctx.getImageData(0,0,512,512).data,s=512/n;return Array.from({length:n*n},(_,i)=>{let x=Math.floor((i%n+.5)*s),y=Math.floor((Math.floor(i/n)+.5)*s),j=(y*512+x)*4;return d[j]===57&&d[j+1]===125&&d[j+2]===102?1:0})}""",n)
            assert canvas==M.raster(r['A'],r['B'],n)
            fit(pg,width)
        pg.locator('#case').select_option('2');pg.locator('#n').select_option('16')
        assert pg.locator('#grid svg polyline').count()==1
        pg.locator('#case').select_option('3');assert pg.locator('#grid svg circle').count()==1
        with pg.expect_download() as down:pg.locator('#csv').click()
        assert Path(down.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
    print('PASS',sha(p),width,'all20 selections and all four visible raster rows, actual canvas pixel centers exact, contact line/point, CSV, no errors/network/overflow')
