import sys,json,io
from pathlib import Path
import numpy as np
from PIL import Image
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P523-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def v(a,b,w):return dict(a=list(bytes.fromhex(a[1:])),b=list(bytes.fromhex(b[1:])),hexA=a,hexB=b,w=w)
for width in (320,1440):
    with page_at(p,width) as pg:
        for a,b,w in [('#000000','#FFFFFF',50),('#FF0000','#00FF00',25),('#0000FF','#00FF00',50),('#FF00FF','#00FFFF',75),('#102030','#D0B090',37),('#141922','#B9C6D8',0),('#141922','#B9C6D8',100)]:
            for id,val in [('a',a),('b',b),('weight',w)]:pg.locator('#'+id).fill(str(val));assert pg.locator('#out').is_hidden()
            pg.locator('#run').click();assert pg.locator('#out').is_visible()
            z=v(a,b,w)
            for i,space in enumerate(('srgb','srgb-linear','oklab')):
                lin,inside,rgb=M.mix(z,space)
                el=pg.locator('#mix'+str(i));actual=el.evaluate('(x)=>getComputedStyle(x).backgroundColor')
                im=Image.open(io.BytesIO(el.screenshot())).convert('RGB')
                vals=[im.getpixel((int(im.width*fx),int(im.height*fy))) for fx,fy in ((.5,.5),(.25,.35),(.75,.65))]
                text=pg.locator('#t'+str(i)).inner_text()
                if inside:
                    for pixel in vals:assert max(abs(q-r) for q,r in zip(pixel,rgb))<=2,(space,z,pixel,rgb)
                    assert text.startswith('理论 RGB ');got=list(map(int,text.split('理论 RGB ')[1].split(', ')));assert max(abs(q-r) for q,r in zip(got,rgb))<=1
                else:
                    assert text.startswith('超sRGB域');got=list(map(float,text.split('线性RGB ')[1].split(', ')));assert np.max(abs(np.array(got)-lin))<=.000051
                assert actual!='rgba(0, 0, 0, 0)'
            fit(pg,width)
        pg.locator('#a').fill('invalid');pg.locator('#run').click();assert pg.locator('#out').is_hidden()
        pg.locator('#pair').select_option('1');assert pg.locator('#out').is_visible()
    print('PASS',sha(p),width,'7 actual UI color mix conditions ×3, 3 screenshot interior pixels each and exact theoretical in/out-gamut display, invalid/preset/stale, offline')
