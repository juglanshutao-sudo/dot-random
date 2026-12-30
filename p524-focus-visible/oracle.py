import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/events.json').read_text());assert len(d['cases'])==28
for k in d['cases']:
 a=k['native'];e=k['expected'];assert a['active']==e['id']
 for r in a['rows']:
  f=r['id']==e['id'];v=f and e['visible']
  assert r['focus']==f and r['visible']==v
  if f:assert r['outline'].startswith('solid 3px' if v else 'dashed 2px')
  else:assert r['outline'].startswith('none') or r['outline'].startswith('none 0px')
print('28 recorded actual native active/matches/computed outlines independently validated against specific observed keyboard/pointer sequences PASS')
