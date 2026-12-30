from pathlib import Path
import gzip,json,hashlib,os,sys,math,io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest()
# Independently reconstruct inverse OKLab by inverting forward LMS and Lab matrices.
L=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
Q=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
def dec(x):return np.array([i/12.92 if i<=.04045 else ((i+.055)/1.055)**2.4 for i in x])
def enc(x):return np.array([12.92*i if i<=.0031308 else 1.055*i**(1/2.4)-.055 for i in x])
def pred(a,b,w,space):
 A=np.array(a)/255;B=np.array(b)/255;D=dec(A);E=dec(B);w=w/100
 if space=='srgb':v=w*A+(1-w)*B;linear=dec(v)
 elif space=='srgb-linear':linear=w*D+(1-w)*E;v=enc(linear)
 else:
  lab=w*(Q@np.cbrt(L@D))+(1-w)*(Q@np.cbrt(L@E));linear=np.linalg.solve(L,np.linalg.solve(Q,lab)**3);v=enc(linear)
 if min(linear)<-1e-6 or max(linear)>1+1e-6:return None
 return np.floor(np.clip(v,0,1)*255+.5).astype(int)
raw=gzip.decompress((r/'evidence/pixels.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(r/'evidence/pixels.sha256').read_text().strip()
cases=json.loads(raw)['cases'];errs=[];outside=0
for c in cases:
 v=c['v']
 for j,k in enumerate(['srgb','srgb-linear','oklab']):
  exp=pred(v['a'],v['b'],v['w'],k)
  if exp is None:assert not c['rows'][j]['inGamut'];outside+=1;continue
  assert c['rows'][j]['inGamut'];e=int(max(abs(exp-np.array(c['actual'][j]))));assert e<=2,(k,v,e);errs.append(e)
print('SHA',sha,len(cases),'archived cases; inverse-matrix model',len(errs),'in-gamut,',outside,'outside, native pixel maximum error',max(errs))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':850},offline=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.goto((r/'index.html').as_uri())
  for A,B,w in [('#153C5D','#C4A0A0',37),('#8899AA','#A04C32',61)]:
   q.locator('#a').fill(A);q.locator('#b').fill(B);q.locator('#weight').fill(str(w));assert q.locator('#out').is_hidden();q.locator('#run').click();assert q.locator('#out').is_visible()
   a=bytes.fromhex(A[1:]);b0=bytes.fromhex(B[1:])
   for i,k in enumerate(['srgb','srgb-linear','oklab']):
    expected=pred(list(a),list(b0),w,k);assert expected is not None
    im=Image.open(io.BytesIO(q.locator('#mix'+str(i)).screenshot(timeout=90000))).convert('RGB')
    got=im.getpixel((im.width//2,im.height//2));assert max(abs(expected-np.array(got)))<=2,(width,k,expected,got)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.close();print(width,'actual native three-space colors for two independent nonarchive inputs PASS')
 b.close()
