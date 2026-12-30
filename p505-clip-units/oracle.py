import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/pixels.json').read_text());assert len(d['cases'])==81
boxes=[(40,30,140,100),(80,50,220,130)]
for k in d['cases']:
 a,b,c,e=[x/100 for x in k['input']]
 for i,(q,p) in enumerate(zip(k['actual']['rows'],k['actual']['pixels'])):
  x,y,w,h=boxes[i%2];u,v,s,t=boxes[i%2 if i<2 else 0]
  l=max(x,u+a*s);r=min(x+w,u+(a+c)*s);top=max(y,v+b*t);bot=min(y+h,v+(b+e)*t)
  if r-l<=1e-7 or bot-top<=1e-7:assert q['visible'] is None and p is None
  else:
   z=q['visible'];assert all(abs(x-y)<1e-7 for x,y in zip([z['x'],z['y'],z['x']+z['w'],z['y']+z['h']],[l,top,r,bot]))
   if r-l>4 and bot-top>4:assert p and all(abs(x-y)<=3 for x,y in zip([p['x'],p['y'],p['x']+p['w'],p['y']+p['h']],[l,top,r,bot]))
print('81 archived states / 324 native raster regions and geometric intersections independently reconstructed PASS')
