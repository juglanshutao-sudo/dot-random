import os,pathlib,json,itertools,io,gzip,hashlib
from PIL import Image
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent;cases=[];negative=[]
def save(b):
 raw=json.dumps(dict(browser=b.version,cases=cases,negative=negative),ensure_ascii=False).encode()
 (r/'evidence/raw.json.gz').write_bytes(gzip.compress(raw));(r/'evidence/raw.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
def check(page,w,extra=''):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(r/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,pref in itertools.product([1440,320],['light','dark']):
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1,color_scheme=pref);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText+=';position:fixed;top:0;left:0;margin:0;z-index:9999'")
  obs={}
  for scheme,disabled in itertools.product(['light','dark','light dark','normal'],['0','1']):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(scheme=scheme,disabled=disabled))
   rects=page.evaluate("Object.fromEntries(['swatch','field','nativeButton','nativeSelect','check'].map(k=>{let e=$(k).getBoundingClientRect();return [k,[e.x,e.y,e.width,e.height]]}))")
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');samples={}
   for k,(x,y,ww,hh) in rects.items():
    pts=[(int(x+ww*.2),int(y+hh*.5)),(int(x+ww*.5),int(y+hh*.5))]
    samples[k]=[im.getpixel(pt) for pt in pts]
   canvas=a['styles']['swatch']['background'];rgb=tuple(map(int,canvas.removeprefix('rgb(').removesuffix(')').split(', ')))
   assert samples['swatch'][0]==rgb,(canvas,samples)
   assert a['preference']==pref and bool(int(disabled))==page.evaluate("$('field').disabled")
   obs[(scheme,disabled)]=(canvas,samples)
   cases.append(dict(viewport=w,preference=pref,actual=a,rects=rects,samples=samples,png_sha256=hashlib.sha256(png).hexdigest(),rgb_hex=im.tobytes().hex()))
  for disabled in ['0','1']:
   light=obs[('light',disabled)][0];dark=obs[('dark',disabled)][0];assert light!=dark
   assert obs[('light dark',disabled)][0]==(dark if pref=='dark' else light)
   try:assert light==dark
   except AssertionError:negative.append(dict(assumption='Canvas colors invariant',light=light,dark=dark))
   else:raise AssertionError('V0 unexpectedly passed')
  page.evaluate("probe.style.position='';probe.style.top='';probe.style.left='';probe.style.zIndex=''");page.locator('#scheme').select_option('dark');page.locator('#disabled').select_option('0');assert not errors
  if pref=='dark':check(page,w)
  page.close()
 save(b);b.close()
assert len(negative)==8
print(len(cases),'color-scheme native DOM and actual screenshot pixel states PASS')
