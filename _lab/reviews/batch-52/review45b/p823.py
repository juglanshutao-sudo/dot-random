import pathlib,sys,json,gzip,hashlib,math,subprocess,numpy as np
from scipy.ndimage import convolve
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2],sys.argv[3] if len(sys.argv)>3 and sys.argv[3].startswith('0.') else '0.1.0');raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];data=json.loads(raw)
def check(e):
 n=e['n'];ideal=np.array(e['ideal'],dtype=float).reshape(n,n);inp=np.array(e['input'],dtype=float).reshape(n,n);k=np.array([1,4,6,4,1]);G=np.outer(k,k)/256
 clean=convolve(ideal,G,mode='nearest');assert np.allclose(clean.ravel(),e['clean'],atol=1e-12)
 u=inp+e['gain']*(inp-convolve(inp,G,mode='nearest'));l=inp+e['gain']*(inp-convolve(inp,np.array([[0,1,0],[1,0,1],[0,1,0]])/4,mode='nearest'))
 assert np.allclose(u.ravel(),e['u'],atol=1e-11) and np.allclose(l.ravel(),e['l'],atol=1e-11)
 flat=abs(ideal-clean)<1e-9
 for a,m in zip([inp,u,l],e['metrics']):
  assert np.allclose([m['mse'],m['rms'],m['clip']],[np.mean((a-ideal)**2),np.sqrt(np.mean((a[flat]-ideal[flat])**2)),np.count_nonzero((a<0)|(a>255))],atol=1e-10)
for e in data:check(e)
for typ,noise,seed,gain,n in [(1,11,284,.73,31),(2,31,876,1.44,43)]:
 code=f'let m=require({json.dumps(str(p/"core.js"))});let d=m.dataset({typ},{noise},{seed},{n});let gain={gain},u=m.sharp(d.input,d.n,"unsharp",gain),l=m.sharp(d.input,d.n,"lap",gain);console.log(JSON.stringify({{...d,gain,u,l,metrics:[m.measure(d,d.input),m.measure(d,u),m.measure(d,l)]}}))'
 check(json.loads(subprocess.check_output(['node','-e',code])))
print('archive',len(data),'fresh2 independent SciPy convolution and metrics PASS',flush=True)
def exercise(page,w):
 for k,i in [('type',1),('noise',2),('gain',1),('seed',1)]:page.select_option('#'+k,index=i)
 with page.expect_download() as d:page.click('#export')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e);assert e['seed']==88 and e['type']==1 and e['noise']==24,e.keys();return (e['seed'],e['metrics'])
if '--oracle-only' not in sys.argv:browsers(p,exercise)
