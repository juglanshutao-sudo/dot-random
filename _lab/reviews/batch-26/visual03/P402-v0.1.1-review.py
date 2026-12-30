import sys,os,hashlib,math,json
from pathlib import Path
from decimal import Decimal as D,localcontext
from playwright.sync_api import sync_playwright
P=Path(sys.argv[1]);h=hashlib.sha256(P.read_bytes()).hexdigest();print('SHA',h)
ids=['r0','L','d1','k1','d2','k2','d3','k3','Ti','To']
cases=[['.02','1','.005','15','.01','.2','.02','.06','100','20'],['.001','.001','100','.001','100','.001','100','.001','1000','-273.15'],['100','100','1e-6','1000','1e-6','1000','1e-6','1000','-273.15','1000'],['.5','1','.5','1','1','1','2','1','20','20'],['.5','1','.5','1','1','1','2','1','0.30000000000000004','0.3'],['.5','1','.5','1','1','1','2','1','0.3','0.30000000000000004'],['.001','.001','100','.001','100','.001','100','.001','5e-324','0'],['.001','.001','100','.001','100','.001','100','.001','0','5e-324']]
PI=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286')
def oracle(v):
 with localcontext() as ctx:
  ctx.prec=85
  r,L,d1,k1,d2,k2,d3,k3,Ti,To=map(D,v);rows=[];delta=Ti-To
  for d,k in [(d1,k1),(d2,k2),(d3,k3)]:
   rows.append(((r+d)/r).ln()/(2*PI*k*L));r+=d
  R=sum(rows);Q=delta/R
  cum=D(0);temps=[]
  for Rj in rows:
   T1=Ti-delta*cum/R;cum+=Rj;T2=Ti-delta*cum/R;temps.append((Rj,T1,T2,delta*Rj/R))
  return (R,Q,delta),temps
def close(x,y):return math.isclose(float(x),float(y),rel_tol=6e-8,abs_tol=5e-324) or (abs(float(x)-float(y))<2e-7 and x==0)
fail=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(P.resolve().as_uri())
  for v in cases:
   for id,z in zip(ids,v):page.locator('#'+id).fill(z)
   assert page.locator('#stats').inner_text()=='';page.click('#solve')
   s=page.locator('#stats b').all_text_contents();expected,rows=oracle(v)
   assert len(s)==3,(v,page.locator('#status').inner_text());assert all((("下溢" in x) if (j==1 and y!=0 and float(y)==0) else close(x,y)) for j,(x,y) in enumerate(zip(s,expected))),(s,expected)
   got=page.locator('#table tr').all()
   assert len(got)==3
   for j,row in enumerate(got):
    nums=row.locator('td').all_text_contents()[1:];assert all(close(x,y) for x,y in zip(nums,rows[j])),(nums,rows[j])
   status=page.locator('#status').inner_text()
   direction='向外' if expected[2]>0 else '向内' if expected[2]<0 else '等温'
   if direction not in status:fail.append((w,v[-2:],direction,status,s))
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate('[...document.querySelectorAll("svg polyline")].every(p=>! /NaN|Infinity/.test(p.getAttribute("points")))')
  page.locator('#r0').fill('0');page.click('#solve');assert page.locator('#stats').inner_text()==''
  assert not err,err;page.close();print(w,'8 Decimal cases + invalid/stale, graph finite')
 b.close()
print('status failures',fail)
sys.exit(bool(fail))
