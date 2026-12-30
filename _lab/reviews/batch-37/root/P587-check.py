from pathlib import Path
import sys,json,gzip,hashlib,base64,os,io,math
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p587-mask-luminance'
data=json.loads((p/'evidence/pixels.json').read_text());raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(raw)
pairs=[([0,0,0],[255,255,255]),([28,110,166],[238,218,174])]
def expect(c,a,pair,mode):
 f,b=pairs[pair];alpha=a if mode=='alpha' else a*sum(x*y for x,y in zip(c,[.2125,.7154,.0721]))/255
 return [round(y+(x-y)*alpha) for x,y in zip(f,b)]
mx=0
for d in data['cases']:
 x=d['input'];rgb=base64.b64decode(raw[d['rawIndex']]);assert hashlib.sha256(rgb).hexdigest()==d['sha'];im=Image.frombytes('RGB',tuple(d['size']),rgb);v=im.getpixel(tuple(d['pixel']));assert list(v)==d['actual'];z=expect(x['color'],x['a'],x['p'],d['mode']);mx=max(mx,max(abs(a-b) for a,b in zip(v,z)));assert max(abs(a-b) for a,b in zip(v,z))<=3
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);tab=c.new_page();errors=[];tab.on('pageerror',lambda e:errors.append(str(e)));tab.goto((p/'index.html').as_uri());tab.locator('#a').select_option('0.5');tab.locator('#pair').select_option('1')
  # Independent mixed-color gradient, single pixel from same-origin actual element.
  colors=[[75,123,245],[200,40,100],[0,0,0],[255,255,255]]
  for mode in ['alpha','luminance']:
   grad='linear-gradient(to right,'+','.join(f'rgba({r},{g},{bl},.5) {i*25}%,rgba({r},{g},{bl},.5) {(i+1)*25}%' for i,(r,g,bl) in enumerate(colors))+')'
   tab.locator('#alphaLayer').evaluate('(e, a)=>{e.style.maskImage=a[0];e.style.maskMode=a[1]}',[grad,mode])
   im=Image.open(io.BytesIO(tab.locator('#alpha').screenshot())).convert('RGB')
   for i,col in enumerate(colors):
    v=im.getpixel((int((i+.5)*im.width/4),im.height//2));z=expect(col,.5,1,mode);assert max(abs(a-b) for a,b in zip(v,z))<=3,(width,mode,v,z)
  assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errors;c.close()
 b.close()
print('raw byte and 192 actual center pixels exact retrieval; independent formula max channel difference',mx,'+16 new mixed-color samples; dual viewport PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
