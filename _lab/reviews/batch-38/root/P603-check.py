from pathlib import Path
import sys,json,gzip,hashlib,base64,os,io
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p603-background-blend'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(raw);cases=json.loads((p/'evidence/pixels.json').read_text())['cases']
def expected(s,b,a,mode):
 u=[x/255 for x in s];v=[x/255 for x in b];z=[]
 for x,y in zip(u,v):
  p=x if mode=='normal' else x*y if mode=='multiply' else x+y-x*y
  z.append(round(255*(a*p+(1-a)*y)))
 return z
mx=0
for d in cases:
 x=d['input'];rgb=base64.b64decode(raw[d['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==d['sha'];im=Image.frombytes('RGB',tuple(d['size']),rgb);v=list(im.getpixel(tuple(d['pixel'])));assert v==d['actual'];z=expected(x['s'],[[255,255,255],[42,85,155],[223,170,72]][x['b']],x['a'],d['mode']);mx=max(mx,max(abs(a-b) for a,b in zip(v,z)));assert max(abs(a-b) for a,b in zip(v,z))<=3
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#a').select_option('0.5');t.locator('#b').select_option('1')
  colors=[[75,123,245],[200,40,100],[0,0,0],[255,255,255]];back=[42,85,155]
  for mode in ['normal','multiply','screen']:
   grad='linear-gradient(to right,'+','.join(f'rgba({r},{g},{bl},.5) {i*25}%,rgba({r},{g},{bl},.5) {(i+1)*25}%' for i,(r,g,bl) in enumerate(colors))+')'
   t.locator('#normal').evaluate('(e,v)=>{e.style.backgroundImage=v[0];e.style.backgroundBlendMode=v[1]}',[grad,mode])
   im=Image.open(io.BytesIO(t.locator('#normal').screenshot())).convert('RGB')
   for i,col in enumerate(colors):
    v=im.getpixel((int((i+.5)*im.width/4),im.height//2));z=expected(col,back,.5,mode);assert max(abs(a-b) for a,b in zip(v,z))<=3,(width,mode,v,z)
  assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'raw actual pixel retrieval exact; independent standard formula max difference',mx,'24 fresh mixed colors same origin, dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
