import sys,json,io,math,gzip
from pathlib import Path
from PIL import Image
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P507-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();raw=json.loads(gzip.decompress((p/'evidence/pixels.json.gz').read_bytes()));colors=[r['rgb'] for r in raw['cases'][0]['rows']]
for width in (320,1440):
    with page_at(p,width) as pg:
        for b,c in [(100,100),(200,50),(50,200),(300,300),(25,0),(0,300)]:
            pg.locator('#b').fill(str(b));pg.locator('#c').fill(str(c));assert pg.locator('#out').is_visible()
            q=pg.locator('#samples').evaluate('e=>{let box=e.getBoundingClientRect();return [...e.querySelectorAll(".swatch")].map(x=>{let a=x.getBoundingClientRect();return {i:+x.dataset.i,mode:x.dataset.mode,x:a.left-box.left,y:a.top-box.top,w:a.width,h:a.height}})}')
            im=Image.open(io.BytesIO(pg.locator('#samples').screenshot())).convert('RGB')
            assert len(q)==48
            # Independently verify several interior samples for each real displayed filtered CSS swatch.
            for z in q:
                rgb=colors[z['i']];mode=z['mode']
                expected=rgb if mode=='raw' else M.predicted(rgb,b,c,mode,True)
                for fx,fy in ((.5,.5),(.25,.35),(.75,.65)):
                    x=int(z['x']+fx*z['w']);y=int(z['y']+fy*z['h'])
                    actual=im.getpixel((x,y));assert M.error(actual,expected)<=(0 if mode=='raw' else 1),(b,c,z,actual,expected)
            for i,card in enumerate(pg.locator('#samples .card').all()):
                text=card.locator('.prediction').all_inner_texts()
                for mode,s in zip(('BC','CB'),text):
                    a=M.predicted(colors[i],b,c,mode,True);f=M.predicted(colors[i],b,c,mode,False)
                    assert s.startswith(mode+' 逐级 ');got1,got2=s.split(' 逐级 ')[1].split(' · 末尾 ');g1=list(map(int,got1.split('/')));g2=list(map(int,got2.split('/')));assert M.agree(g1,a,M.continuous(colors[i],b,c,mode,True)) and M.agree(g2,f,M.continuous(colors[i],b,c,mode,False))
            fit(pg,width)
        pg.locator('#b').fill('-1');assert pg.locator('#out').is_hidden()
        for id in ('clip','order','identity'):pg.locator('#'+id).click();assert pg.locator('#out').is_visible()
    print('PASS',sha(p),width,'6 actual filtered screenshot configs,16×3 swatches and 3 interior pixels each, actual displayed exact predictions, all controls/invalid, offline')
