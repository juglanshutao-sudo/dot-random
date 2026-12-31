import pathlib,sys,json,subprocess,math,gzip,hashlib,numpy as np
from fractions import Fraction
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw)
def check(e):
 a=np.array(e['image'],dtype=np.int64).reshape(48,48);truth=np.array(e['truth'],bool).reshape(48,48);v=a.ravel();n=v.size;total=int(np.sum(v));best=Fraction(-1);t0=int(v[0])-1
 for t in range(255):
  left=v[v<=t];l=left.size;r=n-l
  if not l or not r:continue
  val=Fraction((int(left.sum())*n-total*l)**2,l*r)
  if val>best:best=val;t0=t
 assert t0==e['threshold'],(e['shape'],e['grade'],e['noise'],t0,e['threshold'])
 w=e['w'];rad=w//2;th=np.zeros_like(a,float)
 for y in range(48):
  for x in range(48):
   q=a[max(0,y-rad):y+rad+1,max(0,x-rad):x+rad+1]
   th[y,x]=q.mean()*(1+.2*(q.std()/128-1))
 assert np.allclose(th.ravel(),e['thresholdMap'],atol=1e-10)
 glob=(a<=t0);local=(a<=th)
 # exact threshold equality numerical round-off harmless only if labels agree
 assert np.array_equal(glob.ravel(),e['global'])
 assert np.array_equal(local.ravel(),e['local'])
 for mask,name in [(glob,'globalMetrics'),(local,'localMetrics')]:
  tp=int(np.sum(mask&truth));fp=int(np.sum(mask&~truth));fn=int(np.sum(~mask&truth));tn=int(np.sum(~mask&~truth));m=e[name]
  assert [tp,fp,fn,tn]==[m[k] for k in ['tp','fp','fn','tn']]
  assert abs(m['iou']-tp/(tp+fp+fn))<1e-12 and abs(m['f1']-2*tp/(2*tp+fp+fn))<1e-12
for e in data:check(e)
for sh,g,n,w in [('strokes',113,17,13),('blocks',52,19,21)]:
 e=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("{sh}",{g},{n},{w})))']));check(e)
print('archive',len(data),'fresh2 direct local mean/std + exact rational Otsu PASS',flush=True)
def exercise(page,w):
 page.select_option('#shape',index=1);page.select_option('#grade',index=2);page.select_option('#noise',index=1);page.select_option('#window',index=2)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e);return (e['shape'],e['grade'],e['noise'],e['w'],e['globalMetrics']['iou'],e['localMetrics']['iou'])
if '--oracle-only' not in sys.argv:browsers(p,exercise)
