import pathlib,sys,subprocess,json,math,hashlib,gzip,numpy as np
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw);print(type(data),len(data),flush=True)
def check(e):
 s,k=e['sigma'],e['k'];a=np.array(e['image']).reshape((33,33));F=np.fft.fft2(a)
 def kernels(t):
  u=np.arange(-math.ceil(4*t),math.ceil(4*t)+1);g=np.exp(-u*u/(2*t*t));g/=g.sum();d=g*(u*u/t**4-1/t**2);d-=d.sum()*g
  v=np.zeros(33);w=np.zeros(33)
  np.add.at(v,u%33,g);np.add.at(w,u%33,d)
  return np.fft.fft(v),np.fft.fft(w)
 g,d=kernels(s);gg,_=kernels(k*s)
 LoG=np.fft.ifft2(F*(np.outer(g,d)+np.outer(d,g))*s*s).real
 DoG=np.fft.ifft2(F*(np.outer(gg,gg)-np.outer(g,g))/(k-1)).real
 for x,y in [(LoG,e['log']),(DoG,e['dog']),(DoG-LoG,e['err'])]:assert np.allclose(x.ravel(),y,atol=1e-12,rtol=1e-9)
 assert abs(np.sqrt(np.mean((DoG-LoG)**2))-e['rmse'])<1e-12
 assert abs(np.max(abs(DoG-LoG))-e['maxError'])<1e-12
 assert abs(LoG[16,16]-e['centerLog'])<1e-12
 assert abs(DoG[16,16]-e['centerDog'])<1e-12
for e in data:check(e)
for shape,s,k in [('blob2',2.13,1.23),('flat',1.98,1.15),('edge',3.17,1.34)]:
 e=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("{shape}",{s},{k})))']))
 check(e)
print('archive48 + fresh3 independent FFT periodic convolutions PASS',flush=True)
def exercise(page,w):
 page.select_option('#shape',index=2);page.select_option('#sigma',index=4);page.select_option('#ratio',index=1)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e)
 assert e['shape']=='edge' and e['sigma']==3.5 and e['k']==1.6,e
 pts=page.locator('#chart polyline').first.get_attribute('points')
 xs=[float(v.split(',')[0]) for v in pts.split()]
 assert np.allclose(np.diff(xs)/np.diff([1,1.5,2,2.5,3.5,4]),130),xs
 return (e['rmse'],e['centerLog'],e['centerDog'])
browsers(p,exercise)
