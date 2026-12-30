import math,hashlib
from decimal import Decimal,localcontext
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p146-beam-diagram/index.html')
def D(v):return Decimal(str(v))
cases=[
 (6,[('point',3,3,12)]),
 (8,[('udl',0,8,4)]),
 (10,[('udl',1,4,5),('point',7,7,10)]),
 (7,[('point',0,0,-10),('point',7,7,15),('udl',1,6,3),('udl',3,7,-7)]),
 (.1,[('point',0,0,1000),('point',.1,.1,-1000)]),
 (10,[]),
 (30,[('point',i*2,i*2,(-1)**i*(i+3)*50) for i in range(12)]),
]
def prepare(length,loads):
 L=D(length);loads=[(t,D(a),D(b),D(w)) for t,a,b,w in loads]
 # moments about right support independently to find A; about left for B.
 fa=sum(w if t=='point' else w*(b-a) for t,a,b,w in loads)
 RA=sum((L-a)*w if t=='point' else w*((L-a)**2-(L-b)**2)/2 for t,a,b,w in loads)/L
 RB=fa-RA
 def at(x,side='right'):
  x=D(x);V=-RB if x<L or x==L and side=='left' else D(0);M=RB*(L-x)
  if x==0 and side=="left":V-=RA
  for t,a,b,w in loads:
   if t=='point':
    if a>x or a==x and side=='left':V+=w
    if a>x:M-=w*(a-x)
   elif b>x:
    q=max(a,x);V+=w*(b-q);M-=w*((b-x)**2-(q-x)**2)/2
  return V,M
 breaks=sorted(set([D(0),L]+[x for t,a,b,w in loads for x in ([a] if t=='point' else [a,b])]))
 cand=breaks.copy()
 for l,r in zip(breaks,breaks[1:]):
  m=(l+r)/2;V,_=at(m);slope=-sum(w for t,a,b,w in loads if t=='udl' and a<m<b)
  if slope:
   root=m-V/slope
   if l<root<r:cand.append(root)
 vals=[at(x)[1] for x in cand];return RA,RB,max(vals),min(vals),at,breaks
with sync_playwright() as s:
 b=s.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for L,loads in cases:
  g.locator('[data-preset="mixed"]').click();g.locator('#L').fill(str(L))
  while g.locator('.part').count()>len(loads):g.locator('[data-remove]').last.click()
  while g.locator('.part').count()<len(loads):g.locator('#add').click()
  for i,row in enumerate(loads):
   el=g.locator('.part').nth(i);el.locator('[data-k=type]').select_option(row[0])
   for k,v in zip(['a','b','w'],row[1:]):el.locator('[data-k='+k+']').fill(str(v))
  assert g.locator('#stats b').count()==0
  g.locator('#solve').click();RA,RB,hi,lo,at,breaks=prepare(L,loads);got=list(map(float,g.locator('#stats b').all_inner_texts()));target=list(map(float,[RA,RB,hi,lo]));print(L,loads,got,target)
  assert len(got)==4 and all(math.isclose(x,y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(got,target))
  check=list(map(float,g.locator('#checks b').all_inner_texts()));assert max(abs(v) for v in check[2:])<1e-7
  assert math.isclose(float(at(check[0])[1]),float(hi),rel_tol=8e-6,abs_tol=1e-8) and math.isclose(float(at(check[1])[1]),float(lo),rel_tol=8e-6,abs_tol=1e-8)
  for x in set(breaks+[D(L)/4,D(L)*D('.73')]):
   g.locator('#exact').fill(str(x));g.locator('#exact').press('Tab');v=list(map(float,g.locator('#point b').all_inner_texts()));expect=[float(at(x,'left')[0]),float(at(x,'right')[0]),float(at(x)[1])];print('x',x,v,expect)
   assert all(math.isclose(a,b,rel_tol=8e-6,abs_tol=1e-8) for a,b in zip(v,expect))
  assert g.locator('#shear polyline').count()==1 and g.locator('#moment polyline').count()==1
 g.locator('#exact').fill('-1');g.locator('#exact').press('Tab');assert '保留' in g.locator('#status').inner_text()
 g.locator('[data-preset="mixed"]').click();g.locator('[data-k=w]').first.fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="mixed"]').click();g.locator('[data-k=b]').first.fill('0');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="mixed"]').click();g.screenshot(path=str(Path(__file__).with_name('P146-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P146-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
