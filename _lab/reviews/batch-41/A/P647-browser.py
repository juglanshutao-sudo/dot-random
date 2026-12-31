from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P647-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
def gray(pg,id):
 im=np.array(pg.locator('#'+id).evaluate('e=>Array.from(e.getContext("2d").getImageData(0,0,e.width,e.height).data)')).reshape(-1,4);assert np.array_equal(im[:,0],im[:,1]) and np.array_equal(im[:,0],im[:,2]) and np.all(im[:,3]==255);return im[:,0].tolist()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,t,pr in [(32,'constant',10),(64,'spots',2),(32,'gradient',5),(64,'bimodal',10)]:
   pg.locator('#n').select_option(str(n));pg.locator('#type').select_option(t);pg.locator('#p').select_option(str(pr));assert pg.locator('#csv').is_disabled()
   pg.locator('#run').click();a=gray(pg,'orig');assert len(a)==n*n;r=R.ref(a,pr)
   assert gray(pg,'eq')==r['eq'] and gray(pg,'st')==r['st']
   with pg.expect_download() as dl:pg.locator('#csv').click()
   rows=list(csv.DictReader(dl.value.path().read_text().splitlines()));assert len(rows)==256
   for key,col in [('orig','original'),('eq','equalized'),('st','stretched')]:assert [int(q[col]) for q in rows]==r['metrics'][key]['hist']
   for id,key in [('om','orig'),('em','eq'),('sm','st')]:
    vals=list(map(float,re.findall(r'\d+(?:\.\d+)?',pg.locator('#'+id).inner_text())));m=r['metrics'][key];assert np.allclose(vals,[m['sd'],m['entropy'],m['range'],m['levels'],0,255,m['sat']],atol=.000051,rtol=0)
  print('PASS actual offline',w,'four inputs incl constant/clipping, actual transform Canvas all pixels, real CSV all hist bins/metrices/stale')
