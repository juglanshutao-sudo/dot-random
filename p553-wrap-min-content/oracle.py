import pathlib,json,math
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==54
err=0;effects=[]
for q in z['cases']:
 r=q['actual'];m=r['mode'];minw=r['one'] if m=='anywhere' else r['full'];first=max(minw,r['w']-56);err=max(err,abs(r['min']-minw),abs(r['track']-first),abs(r['sideX']-first-8))
 lines=1 if m=='normal' else math.ceil(r['n']/max(1,math.floor(r['w']/r['one']+1e-6)));assert r['fixedHeight']==24*lines
for i in range(0,len(z['cases']),3):
 n,b,a=[q['actual'] for q in z['cases'][i:i+3]];assert b['fixedHeight']==a['fixedHeight'] and b['min']==n['min'];effects.append(b['track']-a['track'])
assert err<.03
print(z['browser'],'54 cases, max geometric error',err,'track narrower anywhere',sum(x>0 for x in effects),'/',len(effects),'max',max(effects),'px, break-word/anywhere fixed-box line counts equal PASS')
