from pathlib import Path
import os,sys,runpy,io,itertools
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);predict=runpy.run_path(str(Path(__file__).with_name('P875-independent.py')),run_name='review')['predict']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready');cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  def mask():return np.max(np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')),axis=2)<90
  obs={}
  for f,c,syn,s in itertools.product(['Genuine','Missing'],['normal','small-caps','all-small-caps'],['none','small-caps'],['aAbB','AAAA']):
   for k,v in [('family',f),('caps',c),('syn',syn),('sample',s)]:page.locator('#'+k).select_option(v)
   a=page.evaluate('window.last');assert a['family']==f and a['caps']==c and a['synthesis']==syn and a['text']==s and a['loaded'] and a['support']
   F=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(F)==1 and F[0]['isCustomFont'] and F[0]['glyphCount']==4
   g,W,R,Q,B=predict(f,c,s);im=mask();y,x=np.nonzero(im)
   if f=='Genuine' or syn=='none' or c=='normal':
    assert abs(a['width']-W)<=2.1 and abs((max(x)-min(x)+1)-(B[2]-B[0]))<=5 and abs((max(y)-min(y)+1)-(B[3]-B[1]))<=3
   if f=='Genuine':
    page.locator('#glyph').evaluate('''(g,c)=>{g.style.fontVariantCaps="normal";g.style.fontFeatureSettings='"smcp" '+(c==="normal"?0:1)+',"c2sc" '+(c==="all-small-caps"?1:0)}''',c)
    assert np.array_equal(im,mask());page.locator('#glyph').evaluate('(g)=>{g.style.fontFeatureSettings="normal"}')
   obs[f,c,syn,s]=im
   print(w,f,c,syn,s,a['width'],int(im.sum()))
  for s in ['aAbB','AAAA']:
   for c in ['normal','small-caps','all-small-caps']:
    assert np.array_equal(obs['Genuine',c,'none',s],obs['Genuine',c,'small-caps',s])
    assert np.array_equal(obs['Missing',c,'none',s],obs['Missing','normal','none',s])
   assert not np.array_equal(obs['Missing','all-small-caps','none',s],obs['Missing','all-small-caps','small-caps',s])
   assert not np.array_equal(obs['Genuine','normal','none',s],obs['Genuine','all-small-caps','none',s])
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
