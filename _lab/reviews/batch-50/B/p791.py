import pathlib,sys,json,gzip,hashlib,math,subprocess,numpy as np
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];data=json.loads(raw)
def calc(source,target):
 # independent rank of each possible input intensity and inverse target order statistic
 sa=np.sort(np.array(source));ta=np.sort(np.array(target));n=len(sa);m=len(ta)
 rank=np.searchsorted(sa,np.arange(256),side='right');eq=(510*rank+n)//(2*n)
 indices=np.maximum(0,(rank*m+n-1)//n-1);match=ta[indices]
 return eq,match
def check(e):
 source=e['source'];target=e['target'];eq,match=calc(source,target)
 assert np.array_equal(eq,e['eqLut']) and np.array_equal(match,e['matchLut'])
 assert np.array_equal(eq[np.array(source)],e['equalized']) and np.array_equal(match[np.array(source)],e['matched'])
 q=np.bincount(target,minlength=256)/len(target)
 for a,k in [(source,'sourceMetrics'),(e['matched'],'matchMetrics'),(e['equalized'],'eqMetrics')]:
  h=np.bincount(a,minlength=256)/len(a);d=abs(np.cumsum(h)-np.cumsum(q));m=e[k]
  assert np.allclose([m['tv'],m['ks'],m['w1'],m['levels']],[.5*np.sum(abs(h-q)),max(d),np.mean(d[:-1]),np.count_nonzero(h)],atol=1e-12)
for e in data:check(e)
# Fresh unequal-length and tied arrays from pure model mapping.
for source,target in [([0,0,1,9,9,255],[4,4,20,31,31]),([95]*7,[0,20,255]),([0,0,255],[17]*9)]:
 z=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).mapLevels({json.dumps(source)},{json.dumps(target)})))']));eq,match=calc(source,target);assert np.array_equal(eq,z['eqLut']) and np.array_equal(match,z['matchLut'])
print('archive',len(data),'fresh unequal-length tie cases order-statistic mapping PASS',flush=True)
def exercise(page,w):
 page.select_option('#source',index=1);page.select_option('#target',index=2);page.select_option('#size',index=1)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e);return (e['sourceName'],e['targetName'],e['n'],e['matchMetrics']['ks'])
browsers(p,exercise)
