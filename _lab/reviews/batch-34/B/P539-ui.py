from native import *
import base64,io,math
from PIL import Image
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for txt,font in [(' AV  ','italic 32px serif'),('jQy','bold 48px sans-serif'),('   ','italic 32px serif')]:
   # choose font if exact listed else default
   if font not in p.locator('#f option').evaluate_all('(es)=>es.map(x=>x.value)'):font=p.locator('#f option').first.get_attribute('value')
   p.fill('#t',txt);p.select_option('#f',font);assert not p.locator('#metrics').inner_text();p.click('#run');a=p.evaluate('last');assert a and a['text']==txt
   z=p.evaluate('''a=>{let c=document.createElement('canvas');c.width=2200;c.height=180;let q=c.getContext('2d');q.font=a.font;q.textAlign='left';q.textBaseline='alphabetic';q.direction='ltr';q.fillText(a.text,80,100);let r=document.createRange();r.selectNodeContents(document.getElementById('word'));return {png:c.toDataURL(),advance:q.measureText(a.text).width,width:r.getBoundingClientRect().width}}''',a)
   im=Image.open(io.BytesIO(base64.b64decode(z['png'].split(',')[1]))).convert('RGBA');alpha=im.getchannel('A');bbox=alpha.getbbox()
   assert abs(z['advance']-a['advance'])<1e-9 and abs(z['width']-a['domWidth'])<.01
   if bbox:
    assert bbox==tuple(a['ink'][k] for k in ['x0','y0','x1','y1']) and sum(alpha.histogram()[1:])==a['ink']['count']
   else:assert a['ink'] is None
  p.fill('#t','');p.click('#run');assert not p.locator('#metrics').inner_text()
  done(p,e,req,w,'3 fresh text cases incl leading/trailing spaces, glyph descenders and whitespace null; independent PNG alpha bbox')
