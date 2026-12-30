import json
rows=json.load(open('evidence/events.json'))['cases']
for r in rows:
 n=r['native'];target=r['expected']['id'];visible=r['expected']['visible']
 assert n['active']==target
 assert [x['id'] for x in n['rows'] if x['focus']]==[target]
 assert [x['id'] for x in n['rows'] if x['visible']]==([target] if visible else [])
 for x in n['rows']:
  assert not x['visible'] or x['focus']
  if x['focus']:assert ('solid 3px' if visible else 'dashed 2px') in x['outline']
print('PASS',len(rows),'archived native focus rows, exclusivity, visible implies focus and style match')
