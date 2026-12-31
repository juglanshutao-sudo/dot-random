from pathlib import Path
import sys,os,json,math,subprocess,hashlib
import numpy as np
from scipy.ndimage import convolve
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p839-bayer'
rng=np.random.default_rng(839);cases=[]
for i in range(44):
 n=[8,15,24,32][i%4];Y,X=np.indices((n,n));truth=np.zeros((n,n,3))
 if i%4==0:truth[:,:,:]=np.where(X[:,:,None]>=n//2,200,40)
 elif i%4==1:truth[:,:,:]=np.where((X+Y)[:,:,None]>=n,200,40)
 elif i%4==2:truth[:,:,:]=np.where((X%2)[:,:,None],225,25)
 else:truth=np.clip(rng.normal(128,40,(n,n,3)),0,255)
 site=np.where((X%2==0)&(Y%2==0),0,np.where((X%2==1)&(Y%2==1),2,1));raw=np.take_along_axis(truth,site[:,:,None],axis=2).squeeze()
 raw=np.clip(raw+rng.uniform(-(i%16),i%16,(n,n)),0,255)
 cases.append(dict(n=n,truth=truth.reshape(-1,3).tolist(),raw=raw.ravel().tolist()))
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>({l:M.recon(x.raw,x.n,'linear'),e:M.recon(x.raw,x.n,'edge')}))))"],input=json.dumps(cases),text=True,cwd=p))
def oracle(raw):
 n=raw.shape[0];Y,X=np.indices(raw.shape);sites=np.where((X%2==0)&(Y%2==0),0,np.where((X%2==1)&(Y%2==1),2,1));lin=[]
 for c in range(3):
  m=(sites==c);count=convolve(m.astype(float),np.ones((3,3)),mode='constant',cval=0);s=convolve(raw*m,np.ones((3,3)),mode='constant',cval=0);lin.append(np.where(m,raw,s/count))
 lin=np.stack(lin,axis=-1);edge=lin.copy()
 # Distinguish direction on missing-green red & blue interior locations; independent vector comparisons.
 l,r,u,d=raw[1:-1,:-2],raw[1:-1,2:],raw[:-2,1:-1],raw[2:,1:-1];h=np.abs(l-r);v=np.abs(u-d);mask=sites[1:-1,1:-1]!=1;green=edge[1:-1,1:-1,1];green[mask&(h<v)]=((l+r)/2)[mask&(h<v)];green[mask&(v<h)]=((u+d)/2)[mask&(v<h)]
 return lin,edge
mx=0;pixels=0;wins=[0,0,0];example=None
for x,r in zip(cases,res):
 n=x['n'];raw=np.array(x['raw']).reshape(n,n);truth=np.array(x['truth']).reshape(n,n,3);a,b=oracle(raw);mx=max(mx,float(abs(a.reshape(-1,3)-r['l']).max()),float(abs(b.reshape(-1,3)-r['e']).max()));assert mx<1e-10
 pixels+=2*n*n*3;ma=float(np.mean((a-truth)**2));mb=float(np.mean((b-truth)**2));wins[0 if ma<mb-1e-10 else 1 if mb<ma-1e-10 else 2]+=1
 if mb>ma+1e-10:example=(ma,mb)
assert wins[0]>0 and wins[1]>0
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:net.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for id,val in [('type','3'),('phase','1')]:t.locator('#'+id).select_option(val)
  for sel in ['noise','seed']:
   loc=t.locator('#'+sel);opts=loc.locator('option').all();loc.select_option(opts[-1].get_attribute('value') or opts[-1].inner_text())
  with t.expect_download() as d:t.locator('#export').click()
  v=json.loads(Path(d.value.path()).read_text());n=v['n'];assert v['seed']==int(t.locator('#seed').input_value());a,b=oracle(np.array(v['raw']).reshape(n,n));assert np.allclose(a.reshape(-1,3),v['linear'],atol=1e-10) and np.allclose(b.reshape(-1,3),v['edge'],atol=1e-10)
  for id,z in [('linear',a),('edge',b)]:
   pix=t.locator('#'+id).evaluate('(el)=>Array.from(el.getContext("2d").getImageData(0,0,el.width,el.height).data)');rgb=np.array(pix).reshape(-1,4)[:,:3];assert np.array_equal(np.floor(np.clip(z.reshape(-1,3),0,255)+.5).astype(int),rgb)
  assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),pixels,'fresh scalar channel values vs independent masked SciPy convolution and directional green, max',mx,'MSE wins linear/edge/tie',wins,'edge-worse example',example,'actual download+canvas dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
