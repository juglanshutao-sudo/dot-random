from pathlib import Path
import sys,os,json,hashlib,base64,re,io,itertools
from PIL import ImageFont,Image
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p875-small-caps'
fonts={}
for family in ['Genuine','Missing']:
 data=base64.b64decode(re.search(r'font-family:'+family+r';src:url\(data:font/ttf;base64,([A-Za-z0-9+/=]+)',(p/'index.html').read_text()).group(1));f=TTFont(io.BytesIO(data));lookup=f['GSUB'].table.LookupList.Lookup;maps={}
 for tag in ['smcp','c2sc']:
  maps[tag]={k:v for rec in f['GSUB'].table.FeatureList.FeatureRecord if rec.FeatureTag==tag for i in rec.Feature.LookupListIndex for st in lookup[i].SubTable for k,v in st.mapping.items()}
 fonts[family]=(data,f,maps)
assert fonts['Genuine'][2]['smcp'] and fonts['Genuine'][2]['c2sc'] and not fonts['Missing'][2]['smcp'] and not fonts['Missing'][2]['c2sc']
records=[];mx=0;synth=0
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,device_scale_factor=1);t=C.new_page();err=[];net=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda e:net.append(e.url) if e.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri());t.evaluate('document.fonts.ready')
  cdp=C.new_cdp_session(t);cdp.send('DOM.enable');cdp.send('CSS.enable');node=cdp.send('DOM.querySelector',{'nodeId':cdp.send('DOM.getDocument')['root']['nodeId'],'selector':'#glyph'})['nodeId']
  t.evaluate("probe.style.cssText='position:fixed;left:0;top:0;margin:0;z-index:9999'")
  for family,size,s in itertools.product(['Genuine','Missing'],[33,51],['caT','XYZ','MuSiC']):
   data,f,maps=fonts[family];cmap=f.getBestCmap();obs={}
   for cap in ['normal','small-caps','all-small-caps']:
    a=t.evaluate('v=>{let g=document.querySelector("#glyph");g.textContent=v.s;g.style.fontSize=v.size+"px";g.style.fontFamily=v.family;g.style.fontVariantCaps=v.cap;g.style.fontSynthesis="none";g.style.fontFeatureSettings="normal";return read()}',dict(s=s,size=size,family=family,cap=cap))
    gs=[cmap[ord(c)] for c in s];gs=[maps['smcp' if c.islower() else 'c2sc'].get(g,g) if cap=='all-small-caps' or cap=='small-caps' and c.islower() else g for c,g in zip(s,gs)]
    adv=sum(f['hmtx'].metrics[g][0]*size/f['head'].unitsPerEm for g in gs);pil=ImageFont.truetype(io.BytesIO(data),size,layout_engine=ImageFont.Layout.RAQM);rp=pil.getlength(s,features=['-kern','smcp' if cap!='normal' else '-smcp','c2sc' if cap=='all-small-caps' else '-c2sc'])
    assert abs(rp-adv)<.2 and abs(adv-a['width'])<=len(s)*.5+.35,(cap,s,a,rp,adv);mx=max(mx,abs(adv-a['width']));ff=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'];assert len(ff)==1 and ff[0]['isCustomFont'] and ff[0]['glyphCount']==len(s)
    pix=t.locator('#probe').screenshot();obs[cap]=pix
    if family=='Genuine':
     t.evaluate('cap=>{let g=document.querySelector("#glyph");g.style.fontVariantCaps="normal";g.style.fontFeatureSettings=String.fromCharCode(34)+"smcp"+String.fromCharCode(34)+" "+Number(cap!=="normal")+","+String.fromCharCode(34)+"c2sc"+String.fromCharCode(34)+" "+Number(cap==="all-small-caps")}',cap);assert pix==t.locator('#probe').screenshot()
    else:
     t.evaluate('()=>{document.querySelector("#glyph").style.fontSynthesis="small-caps"}');b=t.locator('#probe').screenshot();changed=b!=pix;assert changed==(cap=='all-small-caps' or cap=='small-caps' and any(c.islower() for c in s));synth+=changed
    records.append({'viewport':width,'size':size,'text':s,'family':family,'cap':cap,'glyphs':gs,'width':a['width'],'raqm':rp,'pixel_sha':hashlib.sha256(pix).hexdigest()})
   if family=='Missing':assert len(set(obs.values()))==1
   else:assert obs['normal']!=obs['all-small-caps']
  t.evaluate("probe.removeAttribute('style');document.querySelector('#glyph').removeAttribute('style')");t.locator('#family').select_option('Genuine');t.locator('#caps').select_option('all-small-caps');assert not err and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
Path(__file__).with_name('P875-fresh.json').write_text(json.dumps(records,indent=2))
print(len(records),'fresh real GSUB/RAQM width + browser raster comparisons, synthetic changes',synth,'max width error',mx,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
