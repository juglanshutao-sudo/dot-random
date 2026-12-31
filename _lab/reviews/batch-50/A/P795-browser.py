import sys,os,itertools,io,runpy
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def expected(contain,over,pos,x,y):
 local=pos=='absolute' or contain=='paint';cx,cy=(105,35) if local else (65,15)
 inP=40<=x<120 and 20<=y<85;inC=cx<=x<cx+70 and cy<=y<cy+36
 if contain=='paint' or (over=='hidden' and local):inC&=inP
 return ((224,68,56),'child') if inC else ((190,203,203),'parent') if inP else ((255,255,255),'probe')
pts=list(itertools.product([10,50,80,110,125,150,190],[10,25,45,70,100]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1)
  page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate("document.querySelectorAll('.dot').forEach(x=>x.style.visibility='hidden')")
  for contain,over,pos in itertools.product(['none','paint'],['visible','hidden'],['absolute','fixed']):
   page.locator('#contain').select_option(contain);page.locator('#over').select_option(over);page.locator('#pos').select_option(pos)
   page.locator('#probe').scroll_into_view_if_needed()
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
   a=page.evaluate('window.last');assert [a['contain'],a['overflow'],a['position']]==[contain,over,pos]
   hits=page.evaluate("pts=>{let r=document.querySelector('#probe').getBoundingClientRect();return pts.map(([x,y])=>document.elementFromPoint(r.x+x,r.y+y)?.id)}",pts)
   for (x,y),hit in zip(pts,hits):
    px,h=expected(contain,over,pos,x,y);assert hit==h and im.getpixel((x,y))==px,(w,contain,over,pos,x,y,hit,h,im.getpixel((x,y)),px)
   print(w,contain,over,pos,len(pts),'raster/hit samples pass')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
