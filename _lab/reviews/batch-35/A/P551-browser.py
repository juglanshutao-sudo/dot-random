from common import *
from importlib.machinery import SourceFileLoader
import csv,numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P551-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,t,s,extra in [(16,'ring',17,0),(32,'islands',333,1),(48,'sparse',401,0),(64,'ring',4294967295,1)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(!document.getElementById("csv").disabled)throw Error("stale");document.getElementById("run").click()}',dict(n=n,type=t,seed=s,extra=extra))
   with pg.expect_download() as dl:pg.locator('#csv').click()
   rows=list(csv.DictReader(dl.value.path().read_text().splitlines()));assert len(rows)==n*n
   m=[int(r['mask']) for r in rows];e,a,truth,labels=R.ref(n,m,extra)
   assert np.allclose(e,[float(r['exact']) for r in rows],rtol=0,atol=1e-12) and np.allclose(a,[float(r['jfa']) for r in rows],rtol=0,atol=1e-12)
   assert np.array_equal(truth,[int(r['nearest_exact']) for r in rows]) and np.array_equal(labels,[int(r['nearest_jfa']) for r in rows])
   err=abs(e-a);vals=pg.locator('#metrics b').all_inner_texts();assert vals[0]==str((err>1e-12).sum())+' / '+str(n*n) and int(vals[1])==(truth!=labels).sum()
   assert np.allclose([float(v.split()[0]) for v in vals[2:]],[err.max(),err.mean()],atol=.00000051)
   # independent inspect real canvas classification pixels.
   pixels=np.array(pg.evaluate('Array.from(document.querySelector("#d").getContext("2d").getImageData(0,0,'+str(n)+','+str(n)+').data)')).reshape(-1,4)
   ref=np.where((err>1e-12)[:,None],[220,50,55,255],np.where((truth!=labels)[:,None],[225,190,60,255],[35,47,55,255]));assert np.array_equal(pixels,ref)
  pg.locator('#seed').fill('-1');pg.locator('#run').click();assert pg.locator('#csv').is_disabled()
  print('PASS actual offline',w,'four grid sizes, real CSV all points independent, diff canvas all pixels, stale/invalid')
