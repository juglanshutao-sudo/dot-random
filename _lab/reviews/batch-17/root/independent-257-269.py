from pathlib import Path
import gzip,hashlib,json,math,os,sys,collections
import numpy as np
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(pid):return next(root.glob('p'+pid+'-*'))
def read(p):return json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))
def digest(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find('257');rows=read(p);counts=collections.Counter();n=0;maxorth=0;orth_near=0;orth_early=0
for x in rows:
 A=np.array(x['A']);b=np.array(x['b']);v=np.array(x['truth']);Q=np.array(x['Q']);lam=np.array(x['lambda'])
 assert np.max(abs(Q.T@Q-np.eye(len(Q))))<1e-12 and np.allclose(A,Q@np.diag(lam)@Q.T) and min(np.linalg.eigvalsh(A))>0
 true=np.linalg.solve(A,b);assert np.max(abs(v-true))<1e-10
 for i,r in enumerate(x['trace']):
  xx=np.array(r['x']);res=b-A@xx
  assert abs(r['error']-np.linalg.norm(xx-v)/np.linalg.norm(v))<1e-12 and abs(r['residual']-np.linalg.norm(res)/np.linalg.norm(b))<1e-12
  assert r['work']==1+2*i
  if i and x['method']=='sd':
   d=xx-prev;rr=b-A@prev;alpha=(rr@rr)/(rr@A@rr);assert np.linalg.norm(d-alpha*rr)<1e-9
  # For CG independent check actual sequential search steps via A-orthogonality (when numerically material).
  if i and x['method']=='cg' and i<=x['n']:
   d=xx-prev
   for old in directions:
    den=math.sqrt(max(0,d@A@d)*max(0,old@A@old))
    if den>1e-9:
     ratio=abs(d@A@old)/den;maxorth=max(maxorth,ratio)
     if ratio>.02:
      # Finite precision loss of conjugacy is documented. Compare pre-loss direction residual; do not impose exact arithmetic orthogonality.
      if r['residual']<1e-7:orth_near+=1
      else:orth_early+=1
   directions.append(d)
  if i==0:directions=[]
  prev=xx;n+=1
 counts[x['method'],x['status']]+=1
 assert (x['status']=='converged')==(x['trace'][-1]['residual']<=x['tol'])
assert len(rows)==72
# Replay the recurrence using scalar ordered sums and recorded prior x, independently of NumPy dot roundoff.
def dot(a,b):
 out=0.0
 for x,y in zip(a,b):out+=x*y
 return out
def mul(A,v):return [dot(r,v) for r in A]
worst=0
for x in rows:
 if x['method']!='cg':continue
 A=x['A'];r=[u-v for u,v in zip(x['b'],mul(A,x['trace'][0]['x']))];d=r[:];rr=dot(r,r)
 for a,z in zip(x['trace'],x['trace'][1:]):
  Ad=mul(A,d);alpha=rr/dot(d,Ad);expected=[u+alpha*v for u,v in zip(a['x'],d)]
  err=max(abs(u-v) for u,v in zip(expected,z['x']));worst=max(worst,err);assert err<1e-11
  newr=[u-alpha*v for u,v in zip(r,Ad)];nr2=dot(newr,newr);beta=nr2/rr;d=[u+beta*v for u,v in zip(newr,d)];r=newr;rr=nr2
print('independent scalar CG recurrence local max difference',worst)
print('P257',digest(p),len(rows),n,'SPD spectrum, solve, local descent & trace residual work',dict(counts),'max finite precision normalized A-direction overlap',maxorth,'near-converged/other overlaps >.02',orth_near,orth_early)
q=find('269');rows=read(q);n=0;stats=collections.Counter()
for r in rows:
 P=np.array(r['P']);start=np.array(r['start']);target=np.array(r['target'])
 assert np.allclose(P.sum(axis=1),1) and np.all(P>=0) and np.allclose(target@P,target)
 sumv=np.zeros(len(start))
 for t,row in enumerate(r['rows']):
  pnow=start@np.linalg.matrix_power(P,t);sumv+=pnow;avg=sumv/(t+1)
  assert np.allclose(pnow,row['p'],atol=2e-12) and np.allclose(avg,row['avg'],atol=2e-12)
  assert abs(np.sum(abs(pnow-target))/2-row['error'])<2e-12 and abs(np.sum(abs(avg-target))/2-row['avgError'])<2e-12
  n+=1
 stats[r['type']]+=1
assert len(rows)==99
print('P269',digest(q),len(rows),n,'actual matrix power stochastic row sums and TV, projected stationary',dict(stats))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  for project in (p,q):
   c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#cap').fill('1');assert pg.locator('#result tr').count()==0;pg.locator('#solve').click();assert '达上限' in pg.locator('#result').inner_text()
    pg.locator('#initial').select_option('exact');pg.locator('#solve').click();assert pg.locator('#result tr').first.locator('td').nth(1).inner_text()=='0'
   else:
    pg.locator('#type').select_option('periodic');pg.locator('#steps').fill('999');pg.locator('#run').click();assert '当前TV 0.50000，平均TV 0.00000' in pg.locator('#result').inner_text()
    pg.locator('#type').select_option('reducible');pg.locator('#start').fill('0,1,0');pg.locator('#run').click();assert '0.00000, 1.00000, 0.00000' in pg.locator('#result').inner_text()
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(project.name,width)
   print(project.name,width,'actual offline PASS');c.close()
 b.close()
