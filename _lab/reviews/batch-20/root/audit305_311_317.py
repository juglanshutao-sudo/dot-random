from pathlib import Path
from fractions import Fraction as F
import hashlib,json,gzip,math,collections,sys,os
import numpy as np
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(n):return next(root.glob('p'+str(n)+'-*'))
def sha(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find(305);rows=json.loads((p/'evidence/experiment.json').read_bytes());assert len(rows)==140;stats=collections.Counter();maxdiff=0;maxlump=0
cache={}
for r in rows:
 bi,fo,N=r['Bi'],r['Fo'],r['N']
 if bi not in cache:
  lam=np.array([brentq(lambda z:z*math.sin(z)-bi*math.cos(z),k*math.pi,(k+.5)*math.pi,xtol=1e-14) for k in range(128)])
  # Expansion coefficient as projection of constant onto normalized cosine eigenfunctions.
  C=np.sin(lam)/lam/(.5+np.sin(2*lam)/(4*lam));cache[bi]=lam,C
 lam,C=cache[bi];amp=C*np.exp(-lam*lam*fo)
 def t(k):return np.array([amp[:k].sum(),np.sum(amp[:k]*np.sinc(lam[:k]/np.pi)),np.sum(amp[:k]*np.cos(lam[:k]))])
 tr=t(128);a=t(N)
 ref=np.array([r['reference'][x] for x in ('center','mean','surface')]);out=np.array([r[x] for x in ('center','mean','surface')])
 maxdiff=max(maxdiff,float(max(abs(ref-tr))),float(max(abs(out-a))))
 assert max(abs(ref-tr))<1e-12 and max(abs(out-a))<1e-12
 for k,z in enumerate(r['terms']):
  assert abs(z['lambda']-lam[k])<1e-10 and abs(z['C']-C[k])<1e-11 and abs(z['amp']-amp[k])<1e-12
 L=math.exp(-bi*fo);assert abs(L-r['lumped'])<1e-14;assert abs(L-tr[0]-r['centerError'])<1e-12 and abs(L-tr[1]-r['meanError'])<1e-12
 # With lambda_k>k*pi and |C_k|<=4/(2*k*pi-1), rigorous geometric tail bound.
 B=4/(2*math.pi*N-1)*math.exp(-(math.pi*N)**2*fo)/(-math.expm1(-math.pi**2*fo*(2*N+1)))
 assert math.isclose(B,r['tail'],rel_tol=1e-12,abs_tol=1e-300)
 assert max(abs(tr-a))<=B+1e-12 and (B<=1e-10)==r['converged']
 stats[r['converged']]+=1;maxlump=max(maxlump,abs(L-tr[0]),abs(L-tr[1]))
print('P305',sha(p),len(rows),'continuous Robin brentq roots/orthogonal projection coefficients',dict(stats),'max independent difference',maxdiff,'max lumped abs center/mean error',maxlump)
q=find(311);rows=json.loads((q/'evidence/raw.json').read_bytes());stats=collections.Counter();maxerr=0
def stripes(n,f,phase):
 phase=F(str(phase));out=[]
 for i in range(n):
  a,b=F(i,n),F(i+1,n);cuts=[a,b]
  for k in range(-2,2*f+3):
   z=(k-phase)/f
   if a<z<b:cuts.append(z)
  cuts.sort();total=F(0)
  for l,r in zip(cuts,cuts[1:]):total+=(1 if math.floor((l+r)/2*f+phase)%2==0 else -1)*(r-l)
  out.append(float(total*n))
 return np.array(out)
def grid(kind,f,phase,n):
 if kind=='constant':return np.full((n,n),.37)
 if kind=='sine':
  centers=(np.arange(n)+.5)/n
  x=np.sin(2*np.pi*(f*centers+phase))*np.sinc(f/n);y=np.sin(2*np.pi*(f*centers+phase+.13))*np.sinc(f/n)
 else:x=stripes(n,f,phase);y=stripes(n,f,float(F(str(phase))+F(13,100)))
 return .5+.5*y[:,None]*x[None,:]
for r in rows:
 S,D=r['src'],r['dst'];src=grid(r['kind'],r['f'],r['p'],S);truth=grid(r['kind'],r['f'],r['p'],D)
 assert np.max(abs(src-np.array(r['source']).reshape(S,S)))<1e-12 and np.max(abs(truth-np.array(r['truth']).reshape(D,D)))<1e-12
 # Exact integer overlap lengths measured in units of common subdivision S*D.
 W=np.array([[max(0,min((i+1)*S,(j+1)*D)-max(i*S,j*D))/S for j in range(S)] for i in range(D)])
 area=W@src@W.T;ix=np.minimum(S-1,((2*np.arange(D)+1)*S)//(2*D));near=src[np.ix_(ix,ix)]
 assert np.max(abs(area-np.array(r['area']).reshape(D,D)))<1e-12 and np.max(abs(near-np.array(r['nearest']).reshape(D,D)))<1e-12
 a=np.mean((area-truth)**2);b=np.mean((near-truth)**2);assert abs(a-r['areaMSE'])<1e-13 and abs(b-r['nearestMSE'])<1e-13
 stats['area better' if a<b-1e-12 else 'nearest better' if b<a-1e-12 else 'tie']+=1
 if S%D==0:assert np.max(abs(area-truth))<1e-12
 maxerr=max(maxerr,a)
assert len(rows)==24;print('P311',sha(q),'24 arrays exact rational chess partition, sinc sine, integer overlap matrix',dict(stats),'max area MSE',maxerr)
s=find(317);raw=gzip.decompress((s/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(s/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw);stats=collections.defaultdict(lambda:[0,0,0])
def rng(seed):
 state=seed
 while True:
  state=(state+0x9e3779b9)&0xffffffff
  x=((state^(state>>16))*0x21f0aaad)&0xffffffff;x=((x^(x>>15))*0x735a2d97)&0xffffffff;x=(x^(x>>15))&0xffffffff
  yield x
def draw(g,n):
 while True:
  x=next(g)
  if x<2**32-2**32%n:return x%n
for r in rows:
 n=r['n'];g=rng(r['seed']);source=[draw(g,5 if r['type']=='duplicate' else 100000) for _ in range(n)]
 if r['type'] in ('sorted','reverse'):source.sort(reverse=r['type']=='reverse')
 assert source==r['x'];truth=sorted(source)[r['k']]
 for strategy in r['results']:
  method=strategy['p'];a=source[:];target=r['k'];g=rng(r['seed']);total=0
  for z in strategy['trace']:
   pivot=a[0] if method=='first' else a[draw(g,len(a))] if method=='random' else sorted([a[0],a[len(a)//2],a[-1]])[1]
   L=[x for x in a if x<pivot];E=[x for x in a if x==pivot];G=[x for x in a if x>pivot];pc=3 if method=='median3' else 0
   assert (len(a),target,pivot,pc,len(L),len(E),len(G))==(z['n'],z['k'],z['pivot'],z['pivotComparisons'],z['less'],z['equal'],z['greater'])
   total+=len(a)+pc
   if target<len(L):a=L
   elif target<len(L)+len(E):assert pivot==truth;break
   else:a=G;target-=len(L)+len(E)
  assert strategy['value']==truth and strategy['comparisons']==total
  t=stats[r['type'],method];t[0]+=1;t[1]+=total;t[2]=max(t[2],total)
assert len(rows)==192;print('P317',sha(s),'192 actual inputs 576 policy runs exact sorting and RNG/partition traces',dict(stats))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  for project in (p,q,s):
   c=b.new_context(viewport={'width':w,'height':850},offline=True);pg=c.new_page();err=[];net=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#Bi').fill('5');pg.locator('#Fo').fill('0.05');pg.locator('#N').fill('1');assert pg.locator('#result tr').count()==0;pg.locator('#solve').click();assert '未达阈值' in pg.locator('#status').inner_text();pg.locator('#N').fill('16');pg.locator('#solve').click();assert '达到阈值' in pg.locator('#status').inner_text()
   elif project==q:
    for i,d in [(2,13),(21,8),(22,9),(23,13)]:
     pg.locator('#sample').select_option(str(i));assert int(pg.locator('#area').get_attribute('width'))==d
   else:
    pg.locator('#n').fill('1');pg.locator('#k').fill('0');pg.locator('#type').select_option('duplicate');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '排序核对' in pg.locator('#result').inner_text()
    pg.locator('#seed').fill('');pg.locator('#run').click();assert pg.locator('#err').inner_text()
   assert not err and not net and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   print(project.name,w,'actual offline PASS');c.close()
 b.close()
