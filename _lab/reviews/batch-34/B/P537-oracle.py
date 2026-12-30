import json
r=json.load(open('evidence/dialog.json'))['cases']
for q in r:
 s=q['native'];assert s['mode'] in ['closed','modal','nonmodal'] and len(q['logs'])<=16
 step=q['step']
 if 'modal probe denied'==step:assert s['mode']=='modal' and s['active']!='outside'
 if step=='nonmodal probe succeeds':assert s['mode']=='nonmodal' and s['active']=='outside'
 if step=='Esc closes modal':assert s['mode']=='closed' and any(x['kind']=='cancel' for x in q['logs'])
 if step=='explicit modal close':assert s['mode']=='closed'
print('PASS',len(r),'archived native dialog states and focus/probe/close log witnesses')
