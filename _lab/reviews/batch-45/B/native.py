import sys, pathlib, os, json, io, re
from playwright.sync_api import sync_playwright
from PIL import Image
import gzip,hashlib
path=pathlib.Path(sys.argv[1]); num=int(path.name[1:4])
raw=gzip.decompress((path/'evidence/raw.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==(path/'evidence/raw.sha256').read_text().split()[0]
arch=json.loads(raw); print("archived hash",arch['browser'],len(arch['cases']))
for c in arch['cases']:
 a=c['actual']
 if num==713:
  r=a['range']; v=c['target']; actual=max(-r,min(0,v)) if a['dir']=='rtl' else max(0,min(r,v))
  assert actual==a['scroll'] and abs(a['right']-a['left']-r)<1.1
 elif num==714:
  f,g=(((239,101,74),(33,79,153)),((255,211,91),(19,123,120)))[c['palette']]
  assert [tuple(x) for x in c['pixels']]==[f,f if c['order']=='stroke fill' else g,g,(255,255,255)]
 elif num==715:
  dark=a['declared']=='dark' or (a['declared']=='light dark' and a['preference']=='dark')
  assert all(x[0]<80 if dark else x[0]>220 for x in c['samples']['swatch'])
 elif num==716:
  assert a['valid']==(not(a['valueMissing'] or a['typeMismatch'] or a['patternMismatch']))
def check(page,width):
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if not r.url.startswith(('file:','data:')) else None)
    page.goto((path/'index.html').resolve().as_uri())
    def sel(id,v): page.select_option('#'+id,index=v)
    def current(): return page.evaluate('window.last')
    cases=0
    if num==713:
      for d in range(2):
       sel('dir',d)
       for s in range(2):
        sel('size',s)
        for v in (-999,-107,0,61,987):
         page.fill('#target',str(v)); page.click('#apply')
         a=current(); expected=max(-a['range'],min(0,v)) if d==0 else max(0,min(a['range'],v))
         assert a['scroll']==expected,(a,expected)
         assert abs(a['left']-(-a['range']-expected if d==0 else -expected))<1.5,a
         assert abs(a['right']-( -expected if d==0 else a['range']-expected))<1.5,a
         cases+=1
    elif num==714:
      for p in range(2):
       sel('palette',p)
       fill,stroke=(((239,101,74),(33,79,153)),((255,211,91),(19,123,120)))[p]
       for s in range(2):
        sel('sw',s)
        for o in range(3):
         sel('order',o)
         im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
         for x,expected in [(48,fill),(29,fill if o==2 else stroke),(26,stroke),(10,(255,255,255)),(31,fill if o==2 else stroke)]:
          a=im.getpixel((2*x,56));assert a==expected,(o,p,s,x,a,expected)
         cases+=1
    elif num==715:
      for theme in ['light','dark']:
       page.emulate_media(color_scheme=theme)
       for s in range(4):
        sel('scheme',s)
        for d in range(2):
         sel('disabled',d);a=current()
         dark=s==1 or (s==2 and theme=='dark')
         assert a['preference']==theme,a
         assert all(page.locator('#'+id).is_disabled()==bool(d) for id in ['field','nativeButton','nativeSelect','check'])
         rgb=Image.open(io.BytesIO(page.locator('#swatch').screenshot())).convert('RGB').getpixel((40,15))
         assert rgb[0]<80 if dark else rgb[0]>220,(theme,s,d,rgb,a)
         assert a['styles']['swatch']['background']==f'rgb({rgb[0]}, {rgb[1]}, {rgb[2]})',(a,rgb)
         cases+=1
    elif num==716:
      for m in range(2):
       sel('multiple',m)
       for r in range(2):
        sel('required',r)
        for p in range(2):
         sel('pattern',p)
         for value in ['','x@example.invalid','X@example.invalid','x@local','bad','x@example.invalid, y@example.invalid','x@example.invalid,','x+y@example.invalid']:
          page.fill('#field',value); a=current()
          sanit=value.strip()
          if m: sanit=','.join(v.strip() for v in sanit.split(','))
          vals=sanit.split(',') if m else [sanit]
          ty=bool(sanit) and any(not re.fullmatch(r"[A-Za-z0-9+._-]+@[A-Za-z0-9.-]+",v) for v in vals)
          missing=not sanit and r
          pat=bool(sanit) and p and any(not re.fullmatch(r'[a-z]+@example\.invalid',v) for v in vals)
          assert a['value']==sanit,(a,sanit)
          assert a['typeMismatch']==bool(ty),(a,ty)
          assert a['valueMissing']==bool(missing),(a,missing)
          # For invalid email, independent aggregate validity sufficient, UA may short-circuit pattern.
          if not ty: assert a['patternMismatch']==bool(pat),(a,pat)
          assert a['valid']==not_any(ty,missing,pat),(a,ty,missing,pat)
          cases+=1
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
    assert not errors and not external,(errors,external)
    print(num,width,cases,'PASS',current())
def not_any(*a): return not any(a)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':900},offline=True,device_scale_factor=1); pg=c.new_page()
  check(pg,width); c.close()
 b.close()
