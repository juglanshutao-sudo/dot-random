import os,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p66-section-centroid/index.html')
def poly(v):
 A=X=Y=XX=YY=XY=0
 for (x,y),(u,w) in zip(v,v[1:]+v[:1]):
  c=x*w-u*y; A+=c/2;X+=(x+u)*c/6;Y+=(y+w)*c/6
  XX+=(y*y+y*w+w*w)*c/12;YY+=(x*x+x*u+u*u)*c/12;XY+=(2*x*y+x*w+u*y+2*u*w)*c/24
 return A,X,Y,XX,YY,XY
def raw(p):
 t,x,y,w,h,s=p
 if t=='circle':
  r=w/2;A=math.pi*r*r;u=x+r;v=y+r;I=math.pi*r**4/4
  a=(A,A*u,A*v,I+A*v*v,I+A*u*u,A*u*v)
 else:a=poly([(x,y),(x+w,y), (x+w,y+h),(x,y+h)] if t=='rect' else [(x,y),(x+w,y),(x,y+h)])
 return [s*v for v in a]
def oracle(parts):
 A,X,Y,I,J,K=[sum(v) for v in zip(*map(raw,parts))]
 return [A,X/A,Y/A,I-Y*Y/A,J-X*X/A,K-X*Y/A]
cases=[
 [('rect',-12,5,8,6,1)],
 [('tri',-4,-3,11,7,1)],
 [('rect',-10,-5,20,15,1),('circle',-8,-2,6,6,-1)],
 [('rect',-4,-10,7,6,1),('tri',3,-10,8,5,1),('circle',-1,3,9,9,1)],
 [('rect',0,0,20,20,1),('tri',3,4,4,8,-1),('circle',10,10,5,5,-1)],
 [('rect',-10000,-10000,.1,.1,1)],
]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1250,'height':850});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for parts in cases:
  g.locator('[data-preset="L"]').click()
  while g.locator('.part').count()>len(parts):g.locator('[data-remove]').last.click()
  while g.locator('.part').count()<len(parts):g.locator('#add').click()
  for j,(t,x,y,w,h,sign) in enumerate(parts):
   el=g.locator('.part').nth(j)
   el.locator('[data-k=type]').select_option(t);el.locator('[data-k=sign]').select_option(str(sign))
   for k,v in zip(['x','y','w','h'],[x,y,w,h]):el.locator('[data-k='+k+']').fill(str(v))
  assert g.locator('#stats b').count()==0
  g.locator('#solve').click();got=list(map(float,g.locator('#stats b').all_inner_texts()))
  if len(parts)==1 and parts[0][2]==-10000:
   want=[.01,-9999.95,-9999.95,.1**4/12,.1**4/12,0] # avoid cancellation in raw oracle
  else:want=oracle(parts)
  print(parts,got,want)
  assert len(got)==6 and all(math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-6) for a,b in zip(got,want))
 # invalid overlaps and holes
 g.locator('[data-preset="L"]').click();g.locator('[data-k=y]').nth(1).fill('14');g.locator('#solve').click();assert '重叠' in g.locator('#status').inner_text() and g.locator('#stats b').count()==0
 g.locator('[data-preset="hole"]').click();g.locator('[data-k=x]').nth(1).fill('0');g.locator('#solve').click();assert '孔洞' in g.locator('#status').inner_text()
 g.locator('[data-preset="triangle"]').click();g.locator('[data-k=w]').first.fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="L"]').click();g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P66-mobile.png')),full_page=True)
 assert not errors;assert all(x.startswith(('file:','blob:','data:')) for x in req)
 print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
