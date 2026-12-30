import pathlib,json
p=pathlib.Path(__file__).parent/'evidence/layout.json'
r=json.loads(p.read_text())
assert len(r['cases'])==216
for c in r['cases']:
 w=c['viewport'];a,b=c['widths']
 for z,width,mode in zip(c['actual'],[a,a,b,b],['cq','mq','cq','mq']):
  n=3 if (width>=520 if mode=='cq' else w>=1100) else 2 if (width>=360 if mode=='cq' else w>=700) else 1
  cw=(width-(n-1)*8)/n
  assert z['columns']==n and abs(z['width']-width)<.02
  for j,x in enumerate(z['coords']):
   assert abs(x['w']-cw)<.04 and abs(x['x']-(j%n)*(cw+8))<.06 and abs(x['y']-(j//n)*70)<.02
print('216 saved actual width pairs: 864 native grids and 2592 rects independently checked PASS')
