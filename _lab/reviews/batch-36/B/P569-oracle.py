import json
r=json.load(open('evidence/geometry.json'))['cases']
for q in r:
 a,b=q['full'],q['limited'];assert a['width']==b['width']==q['w']
 assert a['height']==24*a['lines'] and b['height']==24*b['lines']
 assert b['height']==min(a['height'],q['n']*24) and b['css']==str(q['n'])
print('PASS',len(r),'archived actual clamped line geometry and computed CSS')
