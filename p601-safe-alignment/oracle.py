import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==48
overflow=0
for a in z['cases']:
 r=a['actual'];w=r['w'];delta=140-w;x=(delta/2 if r['a']=='center' else delta)
 if r['mode']=='safe' and delta<0:x=0
 assert r['x']==x and r['width']==w and r['startClip']==max(0,-x) and r['endClip']==max(0,x+w-140)
 overflow+=r['startClip']>0
print(z['browser'],'48 actual flex/grid alignment geometries; 8 unsafe start-clipped states expected, count',overflow,'PASS');assert overflow==8
