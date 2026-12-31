from pathlib import Path
import os,sys,json,gzip,hashlib,re,io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p715-native-color-scheme'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];a=json.loads(raw);cases=a['cases'];groups={}
for c in cases:
 im=np.frombuffer(bytes.fromhex(c['rgb_hex']),dtype=np.uint8).reshape(150,236,3);s=c['actual'];assert s['preference']==c['preference']
 for key,(x,y,w,h) in c['rects'].items():
  pts=[(int(x+w*.2),int(y+h*.5)),(int(x+w*.5),int(y+h*.5))];assert [im[yy,xx].tolist() for xx,yy in pts]==c['samples'][key]
 color=[int(x) for x in re.findall(r'\d+',s['styles']['swatch']['background'])];assert color==c['samples']['swatch'][0]
 groups.setdefault((c['viewport'],c['preference'],s['disabled']),{})[s['declared']]=color
for (w,pref,d),g in groups.items():assert g['light']!=g['dark'] and g['light dark']==g[pref]
fresh=0
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  for pref in ['light','dark']:
   c=b.new_context(viewport={'width':width,'height':850},offline=True,color_scheme=pref);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#scheme').select_option('dark');t.locator('#disabled').select_option('0');x=t.evaluate('read()');assert x['declared']=='dark' and x['preference']==pref;assert not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   # Independent simple actual form/canvas fixture. No assumptions about platform-specific button border.
   t.set_content('<style>body{margin:0}#box{position:absolute;left:0;top:0;width:160px;height:80px;background:Canvas;color:CanvasText}input{margin:25px}</style><div id="box"><input value="42"></div>')
   colors={}
   for scheme in ['light','dark','light dark','normal']:
    t.locator('#box').evaluate('(e,s)=>e.style.colorScheme=s',scheme);bg=t.locator('#box').evaluate('e=>getComputedStyle(e).backgroundColor');rgb=tuple(map(int,re.findall(r'\d+',bg)));im=Image.open(io.BytesIO(t.locator('#box').screenshot())).convert('RGB');assert im.getpixel((2,2))==rgb;colors[scheme]=rgb;fresh+=1
   assert colors['light']!=colors['dark'] and colors['light dark']==colors[pref];c.close()
 b.close()
print(len(cases),'archived raw RGB native captures plus',fresh,'fresh independent form fixture, actual 2 viewports x 2 prefs PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
