from pathlib import Path
import os,sys,json,gzip,hashlib,base64,io,collections,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p667-image-rendering'
data=json.loads((p/'evidence/pixels.json').read_text())['cases'];raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
images=[base64.b64decode(x) for x in json.loads(raw)]
palette=[(20,35,65),(240,235,210),(218,75,65),(45,180,180)]
patterns=[[0,1,0,1,1,0,1,0,0,1,0,1,1,0,1,0],[0,0,0,2,0,0,2,3,0,2,3,3,2,3,3,3],[0,0,1,1,0,0,1,1,2,2,3,3,2,2,3,3]]
tot=0
for r in data:
 bits=images[r['rawIndex']];assert hashlib.sha256(bits).hexdigest()==r['sha'];s=r['s'];a=np.frombuffer(bits,dtype=np.uint8).reshape(s,s,3);c=collections.Counter(map(tuple,a.reshape(-1,3)));src=np.array([palette[i] for i in patterns[r['p']]],dtype=np.uint8).reshape(4,4,3);colors=set(map(tuple,src.reshape(-1,3)));mixed=sum(v for k,v in c.items() if k not in colors);assert mixed==r['mixed'] and len(c)==r['unique'] and s*s-mixed==r['paletteCount']
 if s==4 or (r['mode']=='pixelated' and s%4==0):
  assert np.array_equal(a,np.repeat(np.repeat(src,s//4,axis=0),s//4,axis=1));tot+=s*s
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=1);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#size').select_option('12');t.locator('#pattern').select_option(index=2);t.wait_for_function("document.querySelector('#pixelated').complete");assert t.locator('#pixelated').evaluate("x=>getComputedStyle(x).imageRendering")=='pixelated';assert t.locator('#pixelated').evaluate("x=>x.naturalWidth")==4
  img=t.locator('#pixelated');box=img.bounding_box();raw=np.array(Image.open(io.BytesIO(img.screenshot())).convert('RGB'));print('native original bbox',width,box,'capture',raw.shape)
  # Element screenshot includes extra edge pixel for fractional device-coordinate origin;
  # use same actual element, only isolate its placement at integer origin for exact comparison.
  img.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999'}")
  a=np.array(Image.open(io.BytesIO(img.screenshot())).convert('RGB'));src=np.array([palette[i] for i in patterns[2]]).reshape(4,4,3);assert np.array_equal(a,np.repeat(np.repeat(src,3,0),3,1)),(width,a.shape,a.tolist())
  img.evaluate("e=>{e.style.position='';e.style.left='';e.style.top='';e.style.zIndex=''}");assert not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  # Independently generated 3×3 raster with different colors; integer scales vs native noninteger observed palette.
  src=np.array([[[255,0,0],[0,255,0],[0,0,255]],[[0,255,0],[0,0,255],[255,0,0]],[[0,0,255],[255,0,0],[0,255,0]]],dtype=np.uint8);bio=io.BytesIO();Image.fromarray(src).save(bio,format='PNG');uri='data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()
  for s in [3,9,18,11,23]:
   for mode in ['auto','pixelated']:
    t.set_content(f'<style>body{{margin:0}}img{{display:block;width:{s}px;height:{s}px;image-rendering:{mode}}}</style><img src="{uri}">');t.wait_for_function("document.querySelector('img').complete");a=np.array(Image.open(io.BytesIO(t.locator('img').screenshot())).convert('RGB'));assert a.shape==(s,s,3)
    if s==3 or (s%3==0 and mode=='pixelated'):assert np.array_equal(a,np.repeat(np.repeat(src,s//3,0),s//3,1));tot+=s*s
  c.close()
 b.close()
print(len(data),'archived raw native images +20 fresh captures,',tot,'integer exact pixels, native actual panel and finite palette metrics dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
