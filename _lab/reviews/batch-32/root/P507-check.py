from pathlib import Path
import json,hashlib,os,sys,io,math,gzip
from fractions import Fraction
from PIL import Image
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest()
def predict(rgb,b,c,order,staged):
 clip=lambda x:min(255,max(0,x))
 b,c=Fraction(b,100),Fraction(c,100)
 def f(x,o):return x*b if o=='B' else (x-Fraction(255,2))*c+Fraction(255,2)
 vals=[]
 for x in rgb:
  z=f(x,order[0]);z=clip(z) if staged else z;z=clip(f(z,order[1]));vals.append(math.floor(z+Fraction(1,2)))
 return vals
raw=json.loads(gzip.decompress((r/'evidence/pixels.json.gz').read_bytes()));count=0;smax=0;fmax=0;fgt=0
for case in raw['cases']:
 for p in case['pixels']:
  rgb=case['rows'][p['i']]['rgb'];mode=p['mode'];actual=p['pixel']
  if mode=='raw':assert actual==rgb;continue
  s=predict(rgb,case['b'],case['c'],mode,True);f=predict(rgb,case['b'],case['c'],mode,False)
  es=max(abs(a-b) for a,b in zip(s,actual));ef=max(abs(a-b) for a,b in zip(f,actual))
  assert es==p['stageError'] and ef==p['finalError'] and es<=2
  count+=1;smax=max(smax,es);fmax=max(fmax,ef);fgt+=ef>2
print('sha',sha,'independent rational model and recorded pixels',count,'stage max',smax,'final max',fmax,'final >2',fgt)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':820},offline=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto((r/'index.html').as_uri())
  for B,C in [(275,75),(80,280)]:
   z=q.evaluate('([b,c])=>preset(b,c)',[B,C]);pts=q.evaluate('()=>{let o=document.querySelector("#samples").getBoundingClientRect();return [...document.querySelectorAll(".swatch")].map(e=>{let r=e.getBoundingClientRect();return {x:r.x-o.x+r.width/2,y:r.y-o.y+r.height/2,i:+e.dataset.i,mode:e.dataset.mode}})}')
   im=Image.open(io.BytesIO(q.locator('#samples').screenshot(timeout=90000))).convert('RGB')
   for pt in pts:
    rgb=z['rows'][pt['i']]['rgb'];pixel=im.getpixel((int(pt['x']),int(pt['y'])));expected=rgb if pt['mode']=='raw' else predict(rgb,B,C,pt['mode'],True);assert max(abs(a-b) for a,b in zip(pixel,expected))<=2,(B,C,pt,pixel,expected)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close();print(w,'actual native filtered pixel centers for two nonarchive parameter pairs PASS')
 b.close()
