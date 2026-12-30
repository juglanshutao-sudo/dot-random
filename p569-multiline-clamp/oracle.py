import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==72
truncated=0;maxloss=0
for x in z['cases']:
 f=x['full'];l=x['limited'];n=x['n'];assert f['height']%24==l['height']%24==0 and f['width']==l['width']==x['w'] and l['lines']==min(f['height']//24,n) and l['css']==str(n)
 loss=f['lines']-l['lines'];truncated+=loss>0;maxloss=max(maxloss,loss)
print(z['browser'],'72 actual box measurements, truncated',truncated,'max hidden line-box equivalents',maxloss,'PASS')
