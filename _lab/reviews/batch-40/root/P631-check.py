from pathlib import Path
import sys,json,gzip,hashlib,os,numpy as np
from scipy.ndimage import correlate,label
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p631-binary-thinning'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();data=json.loads(raw)
kernel=np.array([[128,1,2],[64,0,4],[32,16,8]],dtype=int)
tab={}
for mode in ['zs','gh']:
 for k in [0,1]:
  lut=[]
  for i in range(256):
   P=[(i>>j)&1 for j in range(8)];N,NE,E,SE,S,SW,W,NW=P
   if mode=='zs':
    a=sum((P[(j+1)%8]-P[j])==1 for j in range(8));ok=2<=sum(P)<=6 and a==1 and (not ((N and E and S) or (E and S and W)) if k==0 else not ((N and E and W) or (N and S and W)))
   else:
    C=sum(not P[j] and (P[(j+1)%8] or P[(j+2)%8]) for j in [0,2,4,6]);n1=sum(bool(P[j] or P[(j+1)%8]) for j in [7,1,3,5]);n2=sum(bool(P[j] or P[(j+1)%8]) for j in [0,2,4,6]);m=(S or SW or not NW) and W if k==0 else (N or NE or not SE) and E;ok=C==1 and 2<=min(n1,n2)<=3 and not m
   lut.append(bool(ok))
  tab[mode,k]=np.array(lut)
tot=0;changed=[]
cross=[[0,1,0],[1,1,1],[0,1,0]]
for d in data:
 n=d['n'];a=np.array(d['mask'],dtype=int).reshape(n,n);assert np.array_equal(a.ravel(),d['frames'][0]);fs=[a.copy()]
 for i,sub in enumerate(d['subs']):
  code=correlate(a,kernel,mode='constant',cval=0);a=a*(~tab[d['method'],i%2][code]);assert np.array_equal(a.ravel(),sub),(d['type'],n,d['method'],i)
  if i%2:fs.append(a.copy())
  tot+=n*n
 assert len(fs)==len(d['frames'])
 for f,frame,m in zip(fs,d['frames'],d['metrics']):
  assert np.array_equal(f.ravel(),frame)
  adj=correlate(f,np.array([[1,1,1],[1,0,1],[1,1,1]]),mode='constant',cval=0)
  ref={'count':int(f.sum()),'end':int(((f==1)&(adj==1)).sum()),'isolated':int(((f==1)&(adj==0)).sum()),'components':int(label(f,np.ones((3,3)))[1]),'holes':int(label(1-np.pad(f,1),cross)[1]-1)}
  assert ref==m,(d['type'],ref,m)
 assert np.array_equal(fs[-1],fs[-2])
 if d['metrics'][0]['components']!=d['metrics'][-1]['components']:changed.append((n,d['type'],d['method']))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#type').select_option('ring');assert t.locator('#step').is_disabled();t.locator('#run').click();assert not t.locator('#step').is_disabled();assert '洞 1' in t.locator('#om').inner_text();t.locator('#step').evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input'))}");assert '轮次 0' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archive independent 256-neighbor lookup, scipy connected components and holes;',tot,'subiteration pixel states; component change cases',changed,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
