from pathlib import Path
import sys,json,gzip,hashlib,base64,os,io
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p635-mix-isolation'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(raw);cases=json.loads((p/'evidence/pixels.json').read_text())['cases'];pairs=[[[50,105,170],[210,170,58]],[[230,195,180],[48,125,90]]]
def expected(s,b,a,mode,iso,inside):
 if iso and not inside:mode='normal'
 out=[]
 for x,y in zip(s,b):
  x/=255;y/=255;z=x if mode=='normal' else x*y if mode=='multiply' else 1-(1-x)*(1-y);out.append(round(255*(a*z+(1-a)*y)))
 return out
mx=0
for d in cases:
 x=d['input'];rgb=base64.b64decode(raw[d['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==d['sha'];im=Image.frombytes('RGB',tuple(d['size']),rgb);v=list(im.getpixel(tuple(d['pixel'])));assert v==d['actual'];z=expected(x['s'],pairs[x['p']][int(x['inside'])],x['a'],x['m'],d['iso'],x['inside']);mx=max(mx,max(abs(a-b) for a,b in zip(v,z)));assert max(abs(a-b) for a,b in zip(v,z))<=3
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').select_option('0.5');t.locator('#mode').select_option('multiply');t.locator('#pair').select_option('1')
  t.locator('#auto').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  colors=[[75,123,245],[200,40,100],[0,0,0],[255,255,255]]
  for iso in [False,True]:
   for mode in ['multiply','screen']:
    t.evaluate('([i,m])=>apply("auto",i,.5,m,1)',[iso,mode])
    grad='linear-gradient(to right,'+','.join(f'rgba({r},{g},{bl},.5) {i*25}%,rgba({r},{g},{bl},.5) {(i+1)*25}%' for i,(r,g,bl) in enumerate(colors))+')';t.locator('#auto .overlay').evaluate('(e,x)=>e.style.backgroundImage=x',grad)
    im=Image.open(io.BytesIO(t.locator('#auto').screenshot())).convert('RGB')
    for i,col in enumerate(colors):
     for inside in [False,True]:
      v=im.getpixel((int((i+.5)*im.width/4),60 if inside else 20));z=expected(col,pairs[1][int(inside)],.5,mode,iso,inside);assert max(abs(a-b) for a,b in zip(v,z))<=3,(width,iso,mode,v,z)
  assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'raw RGB exact +64 new center pixels isolation/inside/outside, independent formula max archived difference',mx,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
