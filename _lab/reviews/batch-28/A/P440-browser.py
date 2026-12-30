import sys,json,math,base64,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P440-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for width in (320,1440):
    with page_at(p,width) as pg:
        for name,seed,n in [('triangle',0,1000),('spiral',4294967295,1000),('lattice',7,16000)]:
            pg.locator('#preset').select_option(name);pg.locator('#seed').fill(str(seed));pg.locator('#count').fill(str(n));assert pg.locator('#save').is_disabled()
            pg.locator('#draw').click();assert pg.locator('#save').is_enabled()
            o=M.replay(M.PRESETS[name],seed,n)
            stat=pg.locator('#status').inner_text()
            assert f'{n:,} 个点' in stat and math.isclose(float(stat.split('ρ = ')[1]),o['rho'],abs_tol=.00005)
            s=pg.locator('#stats').inner_text();assert math.isclose(float(re.search(r'≤ ([0-9.]+)',s).group(1)),o['bound'],abs_tol=.00005)
            assert list(map(int,re.findall(r'映射\d+：(\d+)',s)))==o['counts']
            a=pg.locator('canvas').evaluate('(e)=>e.toDataURL()')
            assert pg.locator('canvas').evaluate('(e)=>{let d=e.getContext("2d").getImageData(0,0,800,800).data;let c=0;for(let i=0;i<d.length;i+=4){if(d[i]!=21||d[i+1]!=29||d[i+2]!=53)c++}return c>10}')
            pg.locator('#draw').click();assert pg.locator('canvas').evaluate('(e)=>e.toDataURL()')==a
            with pg.expect_download() as down:pg.locator('#save').click()
            assert Path(down.value.path()).read_bytes()==base64.b64decode(a.split(',')[1])
            fit(pg,width)
        # user-edit matrix: zero map first; reject noncontracting map; reject count.
        pg.locator('#preset').select_option('triangle');pg.locator('.map input').nth(0).fill('.92');pg.locator('.map input').nth(3).fill('.92')
        pg.locator('#count').fill('100000');pg.locator('#draw').click();assert pg.locator('#save').is_enabled()
        pg.locator('.map input').nth(1).fill('.95');assert pg.locator('#save').is_disabled();pg.locator('#draw').click();assert pg.locator('#save').is_disabled() and '奇异值' in pg.locator('#status').inner_text()
        pg.locator('#preset').select_option('spiral');pg.locator('#count').fill('100001');pg.locator('#draw').click();assert pg.locator('#save').is_disabled()
    print('PASS',sha(p),width,'three native rendered preset stats, repeat pixel exact + actual PNG, editable norm and count boundaries, stale cleared, no errors/network/overflow')
