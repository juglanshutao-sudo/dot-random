import json,pathlib
j=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());n=0;overflow=0
for c in j['cases']:
 a=c['actual'];h=3*a['item'] if a['h']=='auto' else int(a['h'])
 for k,v in a['out'].items():
  g=0 if k=='flex' and a['h']=='auto' else h*a['pct']/100;assert abs(v['height']-h)<.04 and all(abs(x-g)<.04 for x in v['gaps']) and abs(v['end']-(a['item']*3+2*g))<.08
  n+=1;overflow+=v['end']>v['height']+.08
print(j['browser'],n,'independent geometry states PASS; overflowing last item',overflow)
