from pathlib import Path
import os,sys,json,gzip,hashlib,math,subprocess,numpy as np
from scipy.fft import dctn,idctn
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p679-transform-budget'
def haar(n):
 # Wavelet coefficients ordered by dyadic tree level and position; form basis by transforming unit impulses.
 def transform(a):
  z=np.array(a,dtype=float);m=len(z)
  while m>1:
   q=z[:m].copy();z[:m//2]=(q[::2]+q[1::2])/np.sqrt(2);z[m//2:m]=(q[::2]-q[1::2])/np.sqrt(2);m//=2
  return z
 return np.stack([transform(np.eye(n)[i]) for i in range(n)],1)
def verify(r):
 n=r['n'];a=np.array(r['a']).reshape(n,n);c=np.array(r['c']).reshape(n,n);s=np.array(r['s']).reshape(n,n);rec=np.array(r['r']).reshape(n,n);k=r['k']
 if r['t']=='dct':ref=dctn(a,norm='ortho');inv=idctn(s,norm='ortho')
 else:
  H=haar(n);assert np.allclose(H@H.T,np.eye(n),atol=1e-14);ref=H@a@H.T;inv=H.T@s@H
 assert np.allclose(c,ref,rtol=0,atol=1e-11) and np.allclose(rec,inv,rtol=0,atol=1e-11)
 assert np.allclose(np.sum(a*a),np.sum(c*c),rtol=2e-13)
 flat=np.abs(c.flatten());top=np.sort(flat)[::-1][:k];kept=np.abs(s.flatten());assert np.count_nonzero(kept)>0 and np.count_nonzero(kept)<=k and np.all((s==0)|(abs(s-c)<1e-12))
 assert abs(sum(top*top)-sum(kept*kept))<1e-9
 e=rec-a;mse=float(np.mean(e**2));mae=float(np.mean(abs(e)));energy=float(np.sum(s*s)/np.sum(c*c))
 assert abs(mse-r['mse'])<1e-12 and abs(mae-r['mae'])<1e-12 and abs(energy-r['energy'])<1e-12
 assert abs(np.sum((c-s)**2)/n**2-mse)<1e-12
 if mse<1e-28:assert r['psnr'] is None
 else:assert abs(-10*np.log10(mse)-r['psnr'])<1e-9
 return float(np.max(np.abs(ref-c)))
e=p/'evidence';f=next(x for x in e.iterdir() if x.name.endswith('.json.gz'));raw=gzip.decompress(f.read_bytes());dg=next(x for x in e.iterdir() if 'sha256' in x.name);assert hashlib.sha256(raw).hexdigest()==dg.read_text().split()[0]
data=json.loads(raw);maxdiff=max(verify(r) for r in data)
rng=np.random.default_rng(679);fresh=[]
for n in [8,16,32]:
 for k in [2,n,n*n-1]:
  a=rng.random(n*n).tolist()
  for t in ['dct','haar']:fresh.append(dict(a=a,n=n,k=k,t=t))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>({...c,...M.run(c.a,c.n,c.t,c.k)}))))"],cwd=p,input=json.dumps(fresh),text=True))
maxdiff=max(maxdiff,max(verify(r) for r in out))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.select_option('#n','8');t.select_option('#kind','3');t.locator('#k').fill('4');assert t.locator('#budget').inner_text()=='4/64';t.locator('#k').fill('64');assert '∞' in t.locator('#dm').inner_text() and '∞' in t.locator('#hm').inner_text();assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh SciPy DCT and recursive Haar impulse-basis, coefficient/Parseval/reconstruction/max',maxdiff,'dual real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
