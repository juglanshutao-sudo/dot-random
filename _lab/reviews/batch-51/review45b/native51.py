import sys,pathlib,json,gzip,hashlib,io,math,re,numpy as np
from PIL import Image
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw);print('archived',len(arch['cases']),arch['browser'],flush=True)
def exercise(page,w):
 def sel(id,i):page.select_option('#'+id,index=i)
 def now():return page.evaluate('window.last')
 count=0
 if n==809:
  for size in range(2):
   sel('size',size)
   for mode in range(3):
    sel('mode',mode);page.locator('#probe').scroll_into_view_if_needed();a=now()
    h=70 if size else 12 if mode==1 else 52
    assert abs(a['parent']['h']-h)<.1 and abs(a['follow']['y']-(18+h))<.1,a
    pts=[(35,25),(35,46)];exp=['child','child'] if mode==0 else ['parent','parent' if size else 'follow'] if mode==1 else ['probe','probe']
    hit=page.locator('#probe').evaluate("(e,p)=>{let r=e.getBoundingClientRect();return p.map(([x,y])=>document.elementFromPoint(x+r.x,y+r.y).id)}",pts)
    assert hit==exp,(a,hit,exp)
    im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')
    C={'child':(224,68,56),'parent':(190,203,203),'follow':(137,207,192),'probe':(255,255,255)}
    assert [im.getpixel(q) for q in pts]==[C[k] for k in exp],(a,exp)
    count+=1
 elif n==810:
  page.add_style_tag(content='body,section{background:transparent!important}#probe{background:transparent!important}')
  def alpha_snapshot():
   page.evaluate("document.querySelector('main').style.visibility='hidden';document.querySelector('#probe').style.cssText='position:fixed;left:0;top:0;margin:0;visibility:visible;background:transparent;z-index:9999'")
   im=Image.open(io.BytesIO(page.locator('#probe').screenshot(omit_background=True))).convert('RGBA')
   page.evaluate("document.querySelector('main').style.visibility='';document.querySelector('#probe').removeAttribute('style')")
   return im
  for u in range(2):
   sel('units',u)
   for xi,x in enumerate([40,70]):
    sel('x',xi)
    for wi,width in enumerate([80,100]):
     sel('w',wi)
     for ai,op in enumerate([255,128]):
      sel('alpha',ai);a=now()
      im=alpha_snapshot()
      alpha=np.array(im.getchannel('A'));Y,X=np.indices(alpha.shape)
      box=(x+width/4,45,x+3*width/4,75) if u==0 else (max(x,50),30,min(x+width,100),60)
      expected=np.where((X+.5>=box[0])&(X+.5<box[2])&(Y+.5>=box[1])&(Y+.5<box[3]),op,0)
      assert np.max(abs(alpha.astype(int)-expected))<=1,(a,alpha.shape,alpha.max(),box)
      count+=1
  # fresh non-grid target x=55, width90 with user-space region
  page.locator('#target').evaluate("e=>{e.setAttribute('x','55');e.setAttribute('width','90')}")
  im=alpha_snapshot()
  assert im.getchannel('A').getbbox()==(55,30,100,60),im.getchannel('A').getbbox()
 elif n==811:
  page.evaluate('document.fonts.ready');cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument');nid=cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':'#glyph'})['nodeId']
  for si in range(2):
   sel('size',si)
   for sample in range(3):
    sel('sample',sample);obs=[]
    for mode in range(2):
     sel('lig',mode);a=now();assert a['loaded'] and a['kerning']=='none'
     fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont']
     im=Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB');rgb=np.array(im);black=np.all(rgb<90,axis=2);obs.append((a['width'],fonts[0]['glyphCount'],black));count+=1
    assert obs[1][1]==4
    if sample<2:assert obs[0][1]==2 and not np.array_equal(obs[0][2],obs[1][2]),(obs[0][:2],obs[1][:2])
    else:assert obs[0][1]==4 and np.array_equal(obs[0][2],obs[1][2])
    print('actual glyph widths/count',si,sample,obs[0][:2],obs[1][:2],flush=True)
 elif n==812:
  for off in range(2):
   sel('off',off);page.click('#reset');a=now();assert a['selected']==['B','C'] and a['formData']==([['pick','B']] if off else [['pick','B'],['pick','C']]),a;count+=1
   page.locator('#field').select_option(value=['D','A']);a=now();assert a['selected']==['A','D'] and a['formData']==[['pick','A'],['pick','D']],a;count+=1
   page.click('#clear');a=now();assert a['selected']==[] and a['formData']==[];count+=1
   page.click('#reset');a=now();assert a['selected']==['B','C'] and a['disabledC']==bool(off),a;count+=1
  # fresh scripted C selected while disabled, then re-enable and observe serialization
  page.locator('#field').evaluate("(e)=>{for(let o of e.options)o.selected=o.value==='C';e.dispatchEvent(new Event('input',{bubbles:true}))}")
  a=now();assert a['selected']==['C'] and not a['formData'];sel('off',0);assert now()['formData']==[['pick','C']]
 return count
browsers(p,exercise)
