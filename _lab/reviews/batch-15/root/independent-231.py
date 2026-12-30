from pathlib import Path
import gzip,hashlib,json,math,os,sys,bisect
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p231-*'));rows=[]
for f in json.loads((p/'evidence/raw-ledger.json').read_text()):
 a=gzip.decompress((p/'evidence'/f['file']).read_bytes());assert len(a)==f['uncompressedBytes'] and hashlib.sha256(a).hexdigest()==f['uncompressedSHA256'];rows+=json.loads(a)
def pt(ps,t):return [sum(math.comb(3,i)*t**i*(1-t)**(3-i)*ps[i][k] for i in range(4)) for k in (0,1)]
def deriv(ps,t):return [3*sum(math.comb(2,i)*t**i*(1-t)**(2-i)*(ps[i+1][k]-ps[i][k]) for i in range(3)) for k in (0,1)]
def dist(p,a,b):
 u=[b[k]-a[k] for k in (0,1)];d=sum(x*x for x in u);s=0 if not d else max(0,min(1,sum((p[k]-a[k])*u[k] for k in (0,1))/d));return math.dist(p,[a[k]+s*u[k] for k in (0,1)])
n=0;wins=[0,0,0];maxA=maxF=0
for r in rows:
 ps=r['p'];a=r['adaptive'];f=r['fixed'];assert len(a)==len(f)
 for seq in (a,f):
  assert seq[0]['t']==0 and seq[-1]['t']==1
  for x,y in zip(seq,seq[1:]):assert x['t']<y['t']
  for x in seq:assert math.dist(x['p'],pt(ps,x['t']))<1e-10
 if not r['capped']:
  for x,y in zip(a,a[1:]):
   t,u=x['t'],y['t'];q0=pt(ps,t);q3=pt(ps,u)
   q1=[v+(u-t)*d/3 for v,d in zip(q0,deriv(ps,t))];q2=[v-(u-t)*d/3 for v,d in zip(q3,deriv(ps,u))]
   assert max(dist(q1,q0,q3),dist(q2,q0,q3))<=r['eps']+1e-10
 errs=[[],[]]
 ats=[x['t'] for x in a];fts=[x['t'] for x in f]
 for t,x,y,ea,ef in r['samples']:
  v=pt(ps,t);assert math.dist(v,[x,y])<1e-10
  for k,(seq,ts,e) in enumerate(((a,ats,ea),(f,fts,ef))):
   i=max(0,min(len(ts)-2,bisect.bisect_right(ts,t)-1));actual=dist(v,seq[i]['p'],seq[i+1]['p'])
   assert abs(actual-e)<1e-9;errs[k].append(actual)
  n+=1
 aa,ff=map(max,errs);assert math.isclose(aa,r['maxAdaptive'],abs_tol=1e-9) and math.isclose(ff,r['maxFixed'],abs_tol=1e-9)
 maxA=max(maxA,aa);maxF=max(maxF,ff)
 wins[0 if aa<ff-1e-10 else 1 if ff<aa-1e-10 else 2]+=1
assert len(rows)==30 and n==61470
print('P231',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),n,'Bernstein and finite chord distances, control polygon bound via derivative',maxA,maxF,wins)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  for idx in (1,16,22,30):
   pg.locator('#case').select_option(str(idx));r=rows[idx-1];assert abs(float(pg.locator('#am [data-k="max"]').inner_text())-r['maxAdaptive'])<=1e-5
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'curve/degenerate case switch, exact CSV offline PASS');c.close()
 b.close()
