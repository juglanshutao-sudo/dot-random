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
import math
def component(kind,x,pal):
 if kind=='linear':return x*(.6 if pal==0 else -.6)+(.2 if pal==0 else .8)
 t=[0,.25,1] if pal==0 else [1,.75,0]
 if kind=='discrete':return t[min(2,math.floor(x*3))]
 i=min(1,math.floor(x*2));frac=x*2-i;return t[i]+frac*(t[i+1]-t[i])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri());page.evaluate("probe.style.cssText='position:fixed;top:0;left:0;margin:0;z-index:9999;background:white'")
  for kind,pal in itertools.product(['table','discrete','linear'],[0,1]):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(kind=kind,table=pal));png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');source=[];output=[];expected=[]
   for i,r0 in enumerate([0,64,128,192,255]):
    x=25+46*i;src=im.getpixel((x,29));dst=im.getpixel((x,81));q=round(255*max(0,min(1,component(kind,r0/255,pal))));exp=(q,100,160);assert src==(r0,100,160) and max(abs(x-y) for x,y in zip(dst,exp))<=2,(a,src,dst,exp)
    source.append(src);output.append(dst);expected.append(exp)
   cases.append(dict(viewport=w,palette=pal,actual=a,source=source,output=output,expected=expected,width=im.width,height=im.height,rgb_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
   if kind=='discrete' and pal==0:
    try:assert output[1][0]==round(255*component('table',64/255,0))
    except AssertionError:negative.append(dict(assumption='discrete interpolates table',actual=output[1]))
    else:raise AssertionError('V0 passed')
  page.evaluate("probe.removeAttribute('style')");page.locator('#kind').select_option('table');page.locator('#table').select_option('1');assert not errors;check(page,w);page.close()
 save(b);b.close()
assert len(negative)==2
print(len(cases),'native component transfer calibrated pixel cases PASS')
