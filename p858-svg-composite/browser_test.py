import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
def expected(op,insideA,insideB,alpha):
 a=alpha if insideA else 0.;b=alpha if insideB else 0.
 if op=='over':fa,fb=1,1-a
 elif op=='in':fa,fb=b,0
 elif op=='out':fa,fb=1-b,0
 elif op=='atop':fa,fb=b,1-a
 elif op=='xor':fa,fb=1-b,1-a
 else:fa,fb=.5,.5
 r=a*fa;bl=b*fb;out=r+bl
 return (round(255*r/out),0,round(255*bl/out),round(255*out)) if out else (0,0,0,0)
pts=[(50,35,True,False),(100,50,True,True),(150,70,False,True),(200,10,False,False)]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("document.body.style.background='transparent';document.querySelector('main').style.visibility='hidden';probe.style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;background:transparent;z-index:9999'")
  for op,alpha in itertools.product(['over','in','out','atop','xor','arithmetic'],['1','0.5']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(op=op,alpha=alpha));png=page.locator('#probe').screenshot(omit_background=True);im=Image.open(io.BytesIO(png)).convert('RGBA');actual=[im.getpixel((x,y)) for x,y,_,_ in pts];exp=[expected(op,ia,ib,float(alpha)) for _,_,ia,ib in pts]
   assert all(max(abs(u-v) for u,v in zip(px,e))<=3 for px,e in zip(actual,exp)),(a,actual,exp)
   palette={(ia,ib):expected(op,ia,ib,float(alpha)) for ia,ib in itertools.product([False,True],repeat=2)}
   mismatch=0
   for yy in range(im.height):
    for xx in range(im.width):
     ia=30<=xx<110 and 20<=yy<80;ib=85<=xx<165 and 40<=yy<100;want=palette[(ia,ib)];px=im.getpixel((xx,yy))
     mismatch+=int(max(abs(u-v) for u,v in zip(px,want))>3)
   assert mismatch==0,(a,mismatch)
   cases.append(dict(fullPixelMismatch=mismatch,viewport=w,actual=a,points=[s[:2] for s in pts],pixels=actual,expected=exp,width=im.width,height=im.height,rgba_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if op=='arithmetic' and alpha=='1':
    try:assert actual[1]==(255,0,0,255)
    except AssertionError:negative.append(dict(assumption='arithmetic equals source-over',actual=actual[1]))
    else:raise AssertionError('V0 passed')
  page.evaluate("document.body.style.background='';document.querySelector('main').style.visibility='';probe.removeAttribute('style')")
  page.locator('#op').select_option('arithmetic');page.locator('#alpha').select_option('0.5');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native feComposite four-region RGBA states PASS')
