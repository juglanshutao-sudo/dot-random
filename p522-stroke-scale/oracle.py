import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/profiles.json').read_text());assert len(d['cases'])==36
max_th=max_le=0
for k in d['cases']:
 sx,sy,sw,dr=k['input']
 for r in k['actual']:
  a=r['axis'];p=r['profile'];th=sum((255-v)/220 for v in p);hits=[i for i,v in enumerate(a) if 5<=i<len(a)-5 and v<250];le=hits[-1]-hits[0]+1
  assert abs(r['thickness']-th)<1e-8 and r['length']==le
  ref=sw if r['id']=='constant' else sw*(sy if dr=='h' else sx)*r['k']/100;refle=(sx if dr=='h' else sy)*r['k']
  assert abs(ref-th)<=1.5 and abs(refle-le)<=2.5
  max_th=max(max_th,abs(ref-th));max_le=max(max_le,abs(refle-le))
print('36 archived actual SVG states /72 pixel profiles reconstructed: desktop max thickness difference',round(max_th,4),'length',round(max_le,4),'PASS')
