import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/layout.json').read_text());assert len(d['cases'])==28
for k in d['cases']:
 t=k['v']['s'];w=k['v']['w']
 for r in k['rows']:
  assert len(r['chars'])==len(t)
  active=[z for l in r['chars'] for z in l if z['w']>.01];l=min([0]+[z['x'] for z in active]);rt=max([0]+[z['x']+z['w'] for z in active]);m=r['metrics']
  assert (m['lines'],m['spacePositive'],m['visibleRects'])==(round(r['height']/30),sum(c in ' \t' and any(x['w']>.01 for x in r['chars'][i]) for i,c in enumerate(t)),len(active))
  assert abs(m['left']-l)<.001 and abs(m['right']-rt)<.001 and abs(m['overflow']-max(0,rt-w,-l))<.001
for k in d['cases']:
 if k['v']['s']=='A          ' and k['v']['w']==80:
  print('A with trailing spaces, width80 lines:',[r['metrics']['lines'] for r in k['rows']]);assert k['rows'][3]['metrics']['lines']>k['rows'][2]['metrics']['lines']
print('28 archived states /112 actual native Range layouts independently recomputed PASS')
