from pathlib import Path
from fractions import Fraction as F
import gzip,json,hashlib,math,os,sys
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p215-*'));j=p/'evidence/experiment.json';rows=json.loads(j.read_bytes() if j.exists() else gzip.decompress((j.parent/(j.name+'.gz')).read_bytes()))
max_aff=0;max_cor=0;n=0;equal=[]
for r in rows:
 zs=list(map(lambda x:F(str(x)),r['depth']));count=0
 for s in r['samples']:
  w=[F(str(a)).limit_denominator(16) for a in s['w']]
  assert sum(w)==1
  un=[a/z for a,z in zip(w,zs)];total=sum(un)
  target=[float(a/total) for a in un[1:]]
  a=[float(x) for x in w[1:]]
  err1=math.dist(a,target);err2=math.dist(s['correct'],target)
  assert math.dist(a,s['affine'])<1e-10 and math.dist(target,s['truth'])<1e-10 and err2<1e-10 and abs(err1-s['errAffine'])<1e-10
  max_aff=max(max_aff,err1);max_cor=max(max_cor,err2)
  if len(set(zs))==1:equal.append(err1)
  n+=1;count+=1
 assert count==153
assert len(rows)==24 and n==3672 and max_aff>0.7 and max(equal)==0
print('P215',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),n,'exact rational homogeneous interpolation samples',max_aff,max_cor,'equal-depth zero',len(equal))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  pg.locator('#case').select_option('1');assert abs(float(pg.locator('#am [data-k="max"]').inner_text()))<1e-10
  pg.locator('#case').select_option('4');assert float(pg.locator('#am [data-k="max"]').inner_text())>.5
  for v in ('0','152'):
   pg.locator('#sample').fill(v);assert '点 '+v in pg.locator('#point').inner_text()
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert pg.locator('canvas').count()==2 and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote
  print(width,'equal depth, extreme depth, sample seek, exact CSV, offline PASS')
  c.close()
 b.close()
