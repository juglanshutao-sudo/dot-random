import sys,pathlib,json,gzip,hashlib,os,subprocess,math
import numpy as np
from playwright.sync_api import sync_playwright
p=pathlib.Path(sys.argv[1]); raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
def check(e):
 a=np.array(e['image']).reshape(32,32); h=np.zeros((32,32)); shi=h.copy()
 for y in range(3,29):
  for x in range(3,29):
   vx=(a[y-2:y+3,x-1:x+4]-a[y-2:y+3,x-3:x+2]).flatten()/2
   vy=(a[y-1:y+4,x-2:x+3]-a[y-3:y+2,x-2:x+3]).flatten()/2
   T=np.cov(np.array([vx,vy]),bias=True)+np.outer([vx.mean(),vy.mean()],[vx.mean(),vy.mean()])
   l=np.linalg.eigvalsh(T);h[y,x]=l.prod()-.04*l.sum()**2;shi[y,x]=max(0,l[0])
 assert np.allclose(h.ravel(),e['h'],atol=1e-14,rtol=1e-10)
 assert np.allclose(shi.ravel(),e['shi'],atol=1e-14,rtol=1e-10)
 for k,arr in [('hp',h),('sp',shi)]:
  picked=e[k]
  assert all(arr[q['y'],q['x']]>=e['q']*arr.max()-1e-14 for q in picked)
  assert all(math.dist((a['x'],a['y']),(b['x'],b['y']))>3 for i,a in enumerate(picked) for b in picked[:i])
  if arr.max()>1e-12:
   for y,x in np.argwhere(arr>e['q']*arr.max()+1e-14):
    assert any(math.dist((x,y),(q['x'],q['y']))<=3 for q in picked)
data=json.loads(raw);assert len(data)==24
for e in data:check(e)
fresh=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("square",22.8,.053,.17)))']))
check(fresh);print('24 archived + fresh non-grid sample independent eigensystem and coverage PASS')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [1440,320]:
  c=b.new_context(viewport={'width':w,'height':900},offline=True,accept_downloads=True);page=c.new_page();errors=[];remote=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:remote.append(r.url) if not r.url.startswith(('file:','data:','blob:')) else None)
  page.goto((p/'index.html').as_uri());page.select_option('#angle',index=1);page.select_option('#noise',index=2);page.select_option('#shape',index=1)
  page.fill('#x','14');page.fill('#y','17')
  with page.expect_download() as d: page.click('#download')
  e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e)
  assert e['shape']=='edge' and e['angle']==15 and e['noise']==.12
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not remote
  print(w,'PASS',e['hm'],e['sm']);c.close()
 b.close()
