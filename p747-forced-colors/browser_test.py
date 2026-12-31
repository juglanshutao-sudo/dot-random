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
author=[(230,60,65),(142,72,199)]
def rgb(s):return tuple(map(int,s.removeprefix('rgb(').removesuffix(')').split(', ')))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,forced,pref in itertools.product([1440,320],['none','active'],['light','dark']):
  page=b.new_page(viewport={'width':w,'height':820},offline=True,device_scale_factor=1,forced_colors=forced,color_scheme=pref);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((r/'index.html').as_uri())
  page.evaluate("probe.style.cssText+=';position:fixed;left:0;top:0;z-index:9999'")
  for adjust,pal in itertools.product(['auto','none'],range(2)):
   a=page.evaluate("""v=>{for(let [k,val] of Object.entries(v))$(k).value=val;update();return read()}""",dict(adjust=adjust,pal=pal));assert a['active']==(forced=='active')
   coords=page.evaluate("""Object.fromEntries(['swatch','btn','field'].map(k=>{let r=$(k).getBoundingClientRect();return [k,[Math.round(r.x+8),Math.round(r.y+8)]]}))""")
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('RGB');samples={k:im.getpixel(tuple(pt)) for k,pt in coords.items()}
   computed=rgb(a['styles']['swatch']['background']);actual=samples['swatch'];assert actual==computed,(a,samples,coords)
   if forced=='active' and adjust=='auto':
    assert actual!=author[pal]
    try:assert actual==author[pal]
    except AssertionError:negative.append(dict(assumption='author background preserved in forced auto',actual=actual))
    else:raise AssertionError('V0 passed')
   else:assert actual==author[pal],(a,actual,author[pal])
   cases.append(dict(viewport=w,forced=forced,preference=pref,actual=a,coords=coords,samples=samples,width=im.width,height=im.height,rgb_hex=im.tobytes().hex(),png_sha256=hashlib.sha256(png).hexdigest()))
  page.evaluate("probe.style.position='';probe.style.left='';probe.style.top='';probe.style.zIndex=''");page.locator('#adjust').select_option('auto');assert not errors
  if forced=='active' and pref=='light':check(page,w)
  page.close()
 save(b);b.close()
assert len(negative)==8
print(len(cases),'forced-color computed and pixel states PASS')
