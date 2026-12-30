from common import *
import numpy as np,io,base64
from PIL import Image
p=Path(sys.argv[1]).resolve()
cases=[('  A fj  ','italic 32px serif'),('𠀀🐦éj','40px sans-serif'),('WQpxy','32px monospace'),(' ','24px serif'),('T̄ f Æ','32px serif'),('jjjjj','italic 32px serif')]
for w in [320,1440]:
 with page_at(p,w) as pg:
  pg.set_default_timeout(90000)
  for t,f in cases:
   pg.locator('#t').fill(t);pg.locator('#f').select_option(f);assert pg.locator('#metrics strong').count()==0
   pg.locator('#run').click();assert pg.locator('#metrics strong').count()==6
   # New raster at same anchor, independent actual native DOM Range *of visible element*.
   a=pg.evaluate("""v=>{const q=document.createElement('canvas');q.width=2200;q.height=180;const c=q.getContext('2d');c.font=v[1];c.fillText(v[0],80,100);const m=c.measureText(v[0]);let r=new Range();r.selectNodeContents(document.querySelector('#word'));const d=r.getBoundingClientRect(), b=document.querySelector('#marker').getBoundingClientRect().bottom;return [q.toDataURL(),m.width,d.width,m.actualBoundingBoxLeft+m.actualBoundingBoxRight,m.actualBoundingBoxAscent,b-d.top]}""",[t,f])
   img=np.asarray(Image.open(io.BytesIO(base64.b64decode(a[0].split(',')[1]))));ys,xs=np.where(img[:,:,3]>0)
   ref=np.array([a[1],a[2],xs.max()-xs.min()+1 if len(xs) else 0,a[3],a[4],a[5]])
   got=np.array([float(s.split()[0]) for s in pg.locator('#metrics strong').all_inner_texts()]);assert np.max(abs(got-ref))<=.00501,(t,f,got,ref)
   assert pg.locator('#word').text_content()==t
  pg.locator('#t').fill('');pg.locator('#run').click();assert pg.locator('#metrics strong').count()==0 and '1–48' in pg.locator('#status').inner_text()
  pg.locator('#batch').click();assert pg.locator('#table tr').count()==30
  print('PASS actual offline',w,'six extra native texts incl empty ink/combining/supplementary/italic; six metrics independent PNG alpha + native Range; empty rejected; batch rerun')
