from pathlib import Path
import os,sys,json,gzip,hashlib,subprocess,numpy as np,math
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p695-gaussian-box'
def verify(r):
 n=r['n'];R=r['r'];k=r['k'];a=np.array(r['a']).reshape(n,n);g=np.array(r['gaussian']).reshape(n,n);box=np.array(r['box']).reshape(n,n);target=R*(R+1);extent=math.ceil(4*math.sqrt(target));ix=np.arange(-extent,extent+1)
 def kern(s):
  q=np.exp(-ix*ix/(2*s*s));return q/q.sum()
 s=brentq(lambda s:kern(s)@(ix*ix)-target,.02,4*math.sqrt(target),xtol=1e-13);q=kern(s);assert abs(s-k['sigma'])<1e-10 and np.allclose(k['weights'],q,rtol=0,atol=1e-12)
 # Independent circular convolution via spectral transfer, not direct/separable sliding sums.
 def fftkernel(ix,weights):
  z=np.zeros(n);np.add.at(z,ix%n,weights);return np.fft.fft(z)
 G=fftkernel(ix,q);B=fftkernel(np.arange(-R,R+1),np.ones(2*R+1)/(2*R+1))**3;A=np.fft.fft2(a);g0=np.fft.ifft2(A*G[:,None]*G[None,:]).real;b0=np.fft.ifft2(A*B[:,None]*B[None,:]).real
 d=max(np.max(abs(g0-g)),np.max(abs(b0-box)));assert d<2e-12
 e=abs(g0-b0);assert abs(e.mean()-r['mae'])<2e-12 and abs(e.max()-r['max'])<2e-12 and abs(np.mean(e**2)-r['mse'])<2e-12
 assert r['gaussianMAC']==2*n*n*len(q) and r['boxAdds']==6*n*((2*R+1)+2*(n-1)) and r['boxDiv']==6*n*n
 return d
e=p/'evidence';f=next(x for x in e.iterdir() if x.name.endswith('.json.gz'));raw=gzip.decompress(f.read_bytes());dg=next(x for x in e.iterdir() if 'sha256' in x.name);assert hashlib.sha256(raw).hexdigest()==dg.read_text().split()[0]
data=json.loads(raw);maxdiff=max(verify(r) for r in data)
rng=np.random.default_rng(695);cases=[dict(a=rng.random(n*n).tolist(),n=n,r=r) for n in [16,32,64] for r in [1,2,3,4]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>({...c,...M.run(c.a,c.n,c.r)}))))"],cwd=p,input=json.dumps(cases),text=True));maxdiff=max(maxdiff,max(verify(r) for r in out))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.select_option('#n','16');t.select_option('#kind','1');t.select_option('#r','4');assert '方差 20.000000' in t.locator('#metrics').inner_text();assert t.locator('#g').get_attribute('width')=='16'
  with t.expect_download() as dl:t.click('#export')
  assert dl.value.suggested_filename=='filter.csv' and len(Path(dl.value.path()).read_text().splitlines())>1
  assert not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh independent variance root and circular Fourier filter, maximum error',maxdiff,'dual native UI/export PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
