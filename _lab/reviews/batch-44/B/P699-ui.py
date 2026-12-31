from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P699-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w);cdp=p.context.new_cdp_session(p);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument')['root']['nodeId'];nodes={k:cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'#'+k})['nodeId']for k in ['normal','none','auto']}
  for font,size,j in [('serif',48,0),('sans-serif',24,2),('monospace',12,7),('serif',24,11)]:
   for id,v in [('font',font),('size',size),('text',j)]:p.select_option('#'+id,value=str(v))
   a=p.evaluate('record');assert a['font']==font and a['size']==size;fonts={k:cdp.send('CSS.getPlatformFontsForNode',{'nodeId':n})['fonts']for k,n in nodes.items()};R.check(a,fonts)
   direct=p.evaluate("()=>Object.fromEntries(['normal','none','auto'].map(k=>{let e=document.getElementById(k),r=document.createRange();r.selectNodeContents(e);return [k,{w:e.getBoundingClientRect().width,r:r.getBoundingClientRect().width,font:getComputedStyle(e).fontFamily,kerning:getComputedStyle(e).fontKerning}]}))")
   for k,v in direct.items():assert v['w']==a['measure'][k]['width'] and v['r']==a['measure'][k]['range']and v['kerning']==k
   print(w,font,size,a['text'],a['delta'],a['autoDelta'],{k:[f['familyName']for f in v]for k,v in fonts.items()},flush=True)
  done(p,e,req,w,'4 actual font/size/text configs direct DOM+Range and platform font CDP, exact deltas')
