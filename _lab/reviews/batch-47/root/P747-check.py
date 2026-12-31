from pathlib import Path
import os,sys,hashlib,json,io,gzip
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p747-forced-colors'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];data=json.loads(raw)
for a in data['cases']:
 buf=bytes.fromhex(a['rgb_hex']);assert len(buf)==3*a['width']*a['height'];im=Image.frombytes('RGB',(a['width'],a['height']),buf)
 for name,pt in a['coords'].items():assert list(im.getpixel(tuple(pt)))==a['samples'][name]
author=[(230,60,65),(142,72,199)]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  for pref in ['light','dark']:
   c=b.new_context(viewport={'width':width,'height':850},offline=True,color_scheme=pref);t=c.new_page();errors=[];external=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:external.append(q.url) if q.url.startswith(('http:','https:')) else None)
   t.goto((p/'index.html').as_uri())
   for forced in ['none','active','none']:
    t.emulate_media(forced_colors=forced);assert t.evaluate("matchMedia('(forced-colors:active)').matches")== (forced=='active')
    for adjust in ['auto','none']:
     for pal in [0,1]:
      t.locator('#adjust').select_option(adjust);t.locator('#pal').select_option(str(pal))
      v=t.evaluate("()=>{const s=document.querySelector('#swatch'),c=getComputedStyle(s);let z=document.createElement('span');z.style.color='Canvas';document.body.append(z);let bg=getComputedStyle(z).color;z.remove();return {bg:c.backgroundColor,adjust:c.forcedColorAdjust,canvas:bg}}")
      rgb=tuple(map(int,v['bg'][4:-1].split(', ')));im=Image.open(io.BytesIO(t.locator('#swatch').screenshot())).convert('RGB');actual=im.getpixel((9,9));assert actual==rgb,(width,pref,forced,adjust,pal,actual,rgb)
      if forced=='active' and adjust=='auto':assert actual!=author[pal]
      else:assert actual==author[pal]
      assert json.loads(t.locator('#output').inner_text())['active']==(forced=='active') and v['adjust']==adjust
    assert t.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   assert not errors and not external;c.close()
  print(width,'24 native Chromium media transitions/palette states passed')
 b.close()
print(len(data['cases']),'archived raw full-pixel buffer samples, 48 fresh live states PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
