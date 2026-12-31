from pathlib import Path
import os,sys,json,gzip,hashlib,math,subprocess, numpy as np, csv
from numpy.lib.stride_tricks import sliding_window_view
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p663-gradient-angle'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw);pts=0;max_error=0;win=[0,0,0]
for r in data:
 n=r['n'];t=math.radians(r['deg']);co,si=math.cos(t),math.sin(t);ij=np.indices((n,n));dist=(ij[1]-(n-1)/2)*co+(ij[0]-(n-1)/2)*si-.23
 s=r['seed'];noise=[]
 for _ in range(n*n):
  s=(s*1664525+1013904223)&0xffffffff;noise.append(s/2**32)
 a=128+90*np.tanh(dist/r['width'])+r['noise']*(2*np.array(noise).reshape(n,n)-1);assert np.allclose(a,np.array(r['a']).reshape(n,n),rtol=0,atol=2e-12)
 # Inner 3x3 independent dense kernel contractions for every accepted sample.
 view=sliding_window_view(a,(3,3));mask=np.abs(dist[1:-1,1:-1])<=1.5;idx=np.arange(n*n).reshape(n,n)[1:-1,1:-1][mask];patches=view[mask]
 for key,M in [('sobel',np.array([[-1,0,1],[-2,0,2],[-1,0,1]])/8),('scharr',np.array([[-3,0,3],[-10,0,10],[-3,0,3]])/32)]:
  gx=np.einsum('nij,ij->n',patches,M);gy=np.einsum('nij,ij->n',patches,M.T);angle=np.degrees(np.arctan2(gy,gx))-r['deg'];angle=np.abs((angle+180)%360-180);res=r[key];v=np.array(res['samples']);assert np.array_equal(v[:,0],idx) and res['zero']==0
  me=max(np.max(np.abs(gx-v[:,1])),np.max(np.abs(gy-v[:,2])),np.max(np.abs(angle-v[:,3])));max_error=max(max_error,me);assert me<1e-9
  assert abs(np.mean(angle)-res['mean'])<1e-9 and abs(np.partition(angle,math.ceil(.95*len(angle))-1)[math.ceil(.95*len(angle))-1]-res['p95'])<1e-9 and abs(np.max(angle)-res['max'])<1e-9
  pts+=len(idx)
 x=r['sobel']['mean']-r['scharr']['mean'];win[0 if x>1e-10 else 1 if x< -1e-10 else 2]+=1
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();e=[];t.on('pageerror',lambda e0:e.append(str(e0)));t.goto((p/'index.html').as_uri());t.locator('#deg').select_option('75');t.locator('#width').select_option('1.5');t.locator('#noise').select_option('8');t.locator('#seed').select_option('19');assert t.locator('#csv').is_disabled();t.locator('#run').click()
  r=next(r for r in data if (r['deg'],r['width'],r['noise'],r['seed'])==(75,1.5,8,19));assert abs(float(t.locator('#sm').inner_text().split('°')[0].split()[-1])-r['sobel']['mean'])<5.1e-6
  with t.expect_download() as dl:t.locator('#csv').click()
  rows=list(csv.reader(Path(dl.value.path()).read_text().splitlines()))[1:];assert len(rows)==len(r['sobel']['samples'])
  for row,s,h in zip(rows,r['sobel']['samples'],r['scharr']['samples']):assert np.allclose([float(z) for z in row],s+h[1:],rtol=0,atol=1e-9)
  assert not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'actual cases',pts,'independent regenerated image and dense gradients, max discrepancy',max_error,'Scharr better/worse/tie',win,'actual offline CSV/panel dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
