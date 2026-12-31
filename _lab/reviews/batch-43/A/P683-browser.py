from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
m=SourceFileLoader('oracle',str(Path(__file__).with_name('P683-independent.py'))).load_module()
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
    for width in (320,1440):
        for d in (1,2):
            ctx=br.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=d);pg=ctx.new_page();err=[];net=[]
            pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:'))else None)
            pg.goto((m.p/'index.html').as_uri())
            for x,w,b in [(0,20,0),(.25,20.5,.5),(.75,20,1.5)]:
                for key,value in [('x',x),('w',w),('border',b)]:
                    options=pg.locator('#'+key+' option').evaluate_all('(els)=>els.map(e=>e.value)')
                    pg.locator('#'+key).select_option(next(s for s in options if float(s)==value))
                rows=[]
                for method in ['left','translate']:
                    pg.locator('#method').select_option(method)
                    # Actual visible stage; no repositioning/undocumented rendering.
                    pg.locator('#stage').scroll_into_view_if_needed()
                    s=pg.locator('#stage').bounding_box();q=pg.locator('#box').bounding_box()
                    assert abs(q['x']-s['x']-(10+x))<.02 and abs(q['width']-w)<.02
                    image=np.array(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
                    yi=int((s['y']+20)*d);start=int(np.ceil(s['x']*d));end=int(np.floor((s['x']+64)*d))
                    row=image[yi,start:end];offset=s['x']*d-start
                    e=m.bounds(row,offset+(10+x)*d,offset+(10+x+w)*d);assert e<=2.01,(width,d,x,w,b,method,e)
                    assert f'DPR {d}' in pg.locator('#result').inner_text()
                    print(width,d,x,w,b,method,'actual edge deviation',e,'mixed',sum(tuple(t)not in [(255,255,255),(0,0,0),(192,48,64)]for t in row))
                    rows.append(row)
                if x==0:assert np.array_equal(*rows)
            assert pg.evaluate('document.documentElement.scrollWidth')<=width and not err and not net
            print('PASS actual offline',width,'DPR',d,'6 native visible stage scanlines, actual geometry')
            ctx.close()
    br.close()
