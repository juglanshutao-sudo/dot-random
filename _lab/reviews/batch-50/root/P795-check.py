from pathlib import Path
import os,sys,json,hashlib,gzip,io,itertools
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p795-paint-containment'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];data=json.loads(raw)
def expect(contain,over,pos):
 Y,X=np.mgrid[:112,:230];inside=(X>=40)&(X<120)&(Y>=20)&(Y<85);outer=pos=='fixed' and contain=='none';x,y=(65,15) if outer else (105,35);child=(X>=x)&(X<x+70)&(Y>=y)&(Y<y+36);clipping=contain=='paint' or (over=='hidden' and not outer)
 if clipping:child&=inside
 im=np.zeros((112,230,3),np.uint8)+255;im[inside]=(190,203,203);im[child]=(224,68,56)
 return im,inside,child,(x,y)
for z in data['cases']:
 a=z['actual'];im,inside,child,xy=expect(a['contain'],a['overflow'],a['position']);buf=np.frombuffer(bytes.fromhex(z['rgb_hex']),np.uint8).reshape(z['height'],z['width'],3);assert np.array_equal(buf,im)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999;outline:none';document.querySelectorAll('.dot').forEach(x=>x.style.display='none')")
  # real controls plus additional full-field hit tests at grid of 192 interior locations
  for cont,ov,pos in itertools.product(['none','paint'],['visible','hidden'],['absolute','fixed']):
   t.locator('#contain').select_option(cont);t.locator('#over').select_option(ov);t.locator('#pos').select_option(pos)
   exp,inside,child,xy=expect(cont,ov,pos);read=json.loads(t.locator('#output').inner_text());assert abs(read['child']['x']-xy[0])<.1 and abs(read['child']['y']-xy[1])<.1
   a=np.array(Image.open(io.BytesIO(t.locator('#probe').screenshot())).convert('RGB'));assert a.shape==exp.shape and np.array_equal(a,exp)
   pts=[(x,y) for x in range(5,230,15) for y in range(5,112,8)];hits=t.evaluate("pts=>pts.map(([x,y])=>document.elementFromPoint(x,y)?.id)",pts)
   for (x,y),v in zip(pts,hits):assert v==('child' if child[y,x] else 'parent' if inside[y,x] else 'probe')
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');print(width,'8 full native pixel maps and',len(pts)*8,'hit tests passed');c.close()
 b.close()
print(len(data['cases']),'archived full pixel maps, 16 fresh native 230x112 raster maps and hit grids PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
