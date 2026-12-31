from pathlib import Path
import os,sys,json,gzip,hashlib,collections,math,io
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p683-subpixel-raster'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0]
data=json.loads(raw)['cases'];pairs={};obs=0
for c in data:
 r=c['record'];d=r['dpr'];row=[tuple(z) for z in c['row']];assert len(row)==64*d and row[0]==row[-1]==(255,255,255)
 # Match actual geometry; rasterization may round either way within one physical pixel at edges.
 idx=[i for i,z in enumerate(row) if z!=(255,255,255)];assert idx
 assert abs(idx[0]-(10+r['x'])*d)<=2 and abs(idx[-1]+1-(10+r["x"]+r["w"])*d)<=2
 assert abs(r['left']-(10+r['x']))<1e-9 and abs(r['width']-r['w'])<1e-9
 pairs.setdefault((c['viewport'],d,r['x'],r['w'],r['border']),{})[r['method']]=row
 obs+=len(row)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,dpr in [(1440,1),(1440,2),(320,1),(320,2)]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=dpr);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#method').select_option('translate');assert t.evaluate('record.method')=='translate';assert t.evaluate('record.dpr')==dpr;assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  # Independently constructed fresh CSS rectangle using other fractional origins/widths and DPR.
  for x in [.125,.375,.625,.875]:
   for method in ['left','translate']:
    pos=f'left:{9+x}px' if method=='left' else f'left:9px;transform:translateX({x}px)'
    t.set_content(f'<style>body{{margin:0;background:white}}#r{{position:absolute;{pos};top:4px;width:17.5px;height:16px;background:rgb(12,100,200);border:1px solid black;box-sizing:border-box}}</style><div id="r"></div>');box=t.locator('#r').bounding_box();assert abs(box['x']-(9+x))<.02 and box['width']==17.5
    im=Image.open(io.BytesIO(t.screenshot(clip={'x':0,'y':0,'width':40,'height':24}))).convert('RGB');assert im.size==(40*dpr,24*dpr);row=[im.getpixel((j,12*dpr)) for j in range(40*dpr)];non=[i for i,z in enumerate(row) if z!=(255,255,255)];assert abs(non[0]-(9+x)*dpr)<=2 and abs(non[-1]+1-(9+x+17.5)*dpr)<=2
  c.close()
 b.close()
print(len(data),'archived actual scanlines',obs,'pixels;',sum(z['left']!=z['translate'] for z in pairs.values()),'of',len(pairs),'paired distinct; 32 fresh native DPR captures geometry coverage, actual offline dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
