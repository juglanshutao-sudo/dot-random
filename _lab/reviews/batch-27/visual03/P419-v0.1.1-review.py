import sys,os,hashlib,math
from pathlib import Path
import mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=100
P=Path(sys.argv[1]);print('SHA',hashlib.sha256(P.read_bytes()).hexdigest())
cases=[('0','1','.02'),('.01','.01','.001'),('.4','2','.02'),('.5','1','.16303353482158048'),('.5','1','.004333420509983129'),('.6','1','.09478022484215486'),('.7','1','.002114887890106439'),('.9','1','.001523755820519411'),('.9999999999999999','100','.02'),('1','2','.02'),('1.0000000000000002','2','.02'),('10','.01','.001'),('10','100','.2'),('.6','1','.09478022484215484'),('.6','1','.09478022484215487'),('.9','1','.0015237558205194112'),('.9','1','.0015237558205194108')]
def oracle(v):
 z,w,band=map(mp.mpf,v)
 if z<1:
  b=mp.sqrt(1-z*z);peak=mp.pi/(b*w);over=mp.exp(-z*mp.pi/b);err=lambda t:mp.exp(-z*t)*(mp.cos(b*t)+z/b*mp.sin(b*t))
 else:
  peak=None;over=0
  if z==1:err=lambda t:mp.exp(-t)*(1+t)
  else:
   b=mp.sqrt(z*z-1);p=-z+b;q=-z-b;err=lambda t:(q*mp.exp(p*t)-p*mp.exp(q*t))/(q-p)
 if not z:return over*100,peak,None,None
 if z<1:
  k=int(mp.floor(-mp.log(band)*b/(z*mp.pi)));lo=k*mp.pi/b;hi=(k+1)*mp.pi/b;sgn=(-1)**k
 else:
  lo=mp.mpf(0);hi=mp.mpf(1);sgn=1;k=None
  while err(hi)>band:hi*=2
 for _ in range(320):
  mid=(lo+hi)/2
  if sgn*err(mid)>band:lo=mid
  else:hi=mid
 return over*100,peak,hi/w,k
def close(x,y):return math.isclose(float(x),float(y),rel_tol=8e-8,abs_tol=1e-99)
fail=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(P.resolve().as_uri())
  for v in cases:
   for id,z in zip(['z','w','band'],v):page.locator('#'+id).fill(z)
   assert page.locator('#stats').inner_text()=='';page.click('#solve');s=page.locator('#stats b').all_text_contents();over,peak,settle,k=oracle(v)
   assert len(s)==3
   assert (('下溢' in s[0]) if (over>0 and float(over)==0) else close(s[0],over)),(v,s,over)
   if not (s[1]=='无有限峰' if peak is None else close(s[1],peak)):fail.append((w,v,'peak',s[1],str(peak)))
   detail=page.locator('#detail').inner_text()
   if k is not None and f'编号={k}（' not in detail:fail.append((w,v,'extreme',k,detail,s[2],str(settle)))
   if settle is None:assert s[2]=='不安定'
   elif not close(s[2],settle):fail.append((w,v,'settle',s[2],str(settle)))
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate('[...document.querySelectorAll("svg polyline")].every(p=>! /NaN|Infinity/.test(p.getAttribute("points")))')
  page.locator('#z').fill('-1');page.click('#solve');assert page.locator('#stats').inner_text()==''
  assert not err,err;page.close();print(w,len(cases),'100-digit mp cases, invalid/stale, chart finite')
 b.close()
print('failures',fail)
sys.exit(bool(fail))
