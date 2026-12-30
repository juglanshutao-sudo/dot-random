from native import pages,done
from pathlib import Path
import xml.etree.ElementTree as ET,urllib.parse,re
with pages() as b:
 for w,dpr,key in [(320,1,'media'),(320,2,'full'),(320,3,'fixed160'),(1440,1,'half'),(1440,2,'media'),(1440,3,'fixed220'),(500,1,'media'),(501,1,'media')]:
  p=b.new_page(viewport={'width':w,'height':844},offline=True,device_scale_factor=dpr)
  err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url)if r.url.startswith(('http:','https:'))else None)
  p.goto(Path('index.html').resolve().as_uri()+'?sizes='+key);p.locator('#out').wait_for(state='visible')
  z=p.evaluate("""()=>{let el=document.getElementById('probe'),r=el.getBoundingClientRect();return {src:el.currentSrc,sizes:el.sizes,nw:el.naturalWidth,nh:el.naturalHeight,w:r.width,h:r.height,viewport:innerWidth,dpr:devicePixelRatio}}""")
  src=z['src']
  if src.startswith('data:'):data=urllib.parse.unquote(src.split(',',1)[1])
  else:
   url=urllib.parse.urlsplit(src);assert url.scheme=='file'
   path=Path(urllib.parse.unquote(url.path));assert path.parent==Path('assets').resolve() and path.name in [f'candidate-{x}.svg'for x in [160,320,640,960]]
   data=path.read_text()
  xml=ET.fromstring(data);chosen=int(xml.get('width'));assert chosen in [160,320,640,960]and int(xml.get('height'))==chosen*5/8
  assert f'{chosen}w'in p.locator('#selected').inner_text()
  slot={'fixed160':160,'fixed220':220,'half':w/2,'full':w,'media':220 if w<=500 else 440}[key];target=slot*dpr;ideal=next((v for v in [160,320,640,960]if v>=target),960)
  assert f'slot {slot:.1f}px'in p.locator('#env').inner_text() and f'目标 {target:.1f}px，候选 {ideal}w'in p.locator('#comparison').inner_text()
  assert z['dpr']==dpr and z['viewport']==w and abs(z['h']/z['w']-.625)<.02
  p.fill('#width','500');assert p.locator('#out').is_hidden();p.click('#run');assert p.locator('#out').is_hidden()
  p.fill('#width','123');p.select_option('#key','fixed160');p.click('#run');p.locator('#out').wait_for(state='visible')
  assert p.locator('#probe').evaluate('(e)=>e.getBoundingClientRect().width')<=123
  done(p,err,req,w,f'fresh DPR {dpr} {key} actual URI candidate {chosen}, source dimensions, media threshold slot and independent estimates, invalid/stale/edit')
