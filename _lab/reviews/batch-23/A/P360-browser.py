import sys,os,re,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  def setv(vals):
   for id,v in zip(['t','br','bi','c','x','y'],vals):pg.locator('#'+id).fill(str(v))
  setv([45,0,0,0,.5,.5])
  # exact corner duplicates regression: two diagonal source lines should map to length 300√2 px, not zero.
  paths=pg.locator('#dst g path').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("d"))')
  assert len(paths)==10
  lengths=[]
  for path in paths:
   z=list(map(float,re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?',path,re.I)));assert len(z)==4
   lengths.append(math.hypot(z[2]-z[0],z[3]-z[1]))
  assert min(lengths)>1e-6 and sum(abs(v-300*math.sqrt(2))<1e-7 for v in lengths)==2
  for vals in [[30,.4,.2,1,-1,0],[0,1,0,1,.5,.5],[90,2,-2,1.5,2,-2],[0,0,0,0,2,2]]:
   setv(vals)
   if vals==[0,1,0,1,.5,.5]:assert '非可逆' in pg.locator('#info').inner_text() and not pg.locator('#dst g').count()
   else:assert pg.locator('#dst g').count()==1
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#through').click();assert '单位圆像：直线' in pg.locator('#info').inner_text()
  pg.locator('#reset').click();assert '单位圆像：圆' in pg.locator('#info').inner_text()
  assert not errors and not net;print('Chrome',w,'actual 45° full 10 nonzero clipped grid paths / both full diagonals, pole/degenerate/through/reset/bbox/offline PASS')
  ctx.close()
 browser.close()
