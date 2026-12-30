import pathlib,json,re,urllib.parse,collections
d=json.loads((pathlib.Path(__file__).parent/'evidence/choices.json').read_text());assert len(d['cases'])==40
stats=collections.Counter()
for z in d['cases']:
 s=(pathlib.Path(__file__).parent/z['currentSrc']).read_text();w,h=map(int,re.search(r'<svg[^>]* width="(\d+)" height="(\d+)"',s).groups())
 assert z['chosen']==w and h==w*5/8
 vw=z['viewport'];slot={'fixed160':160,'fixed220':220,'half':vw/2,'full':vw,'media':220 if vw<=500 else 440}[z['key']];need=slot*z['dpr'];ref=next((k for k in [160,320,640,960] if k>=need),960)
 assert z['ref']=={'slot':slot,'target':need,'ideal':ref} and 0<z['actualWidth']<=z['requested'];stats['same' if ref==w else 'different']+=1;stats['chosen '+str(w)]+=1
print('Observed source counts:',dict(stats));print('40 recorded actual currentSrc values reconstructed from the encoded SVG intrinsic dimensions; independent sizes/DPR estimate PASS')
