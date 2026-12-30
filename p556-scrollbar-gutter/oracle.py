import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==24
ts={}
for r in z['cases']:
 a=r['actual'];t=r['reference'];m=a['mode'];n=r['n'];g=(0 if n==2 else t) if m=='auto' else t*(2 if m=='stable both-edges' else 1)
 assert a['outer']-a['client']==a['gutter']==g and a['content']==a['client'] and a['left']==(t if m=='stable both-edges' else 0) and (a['scrollHeight']>a['clientHeight'])==(n==12)
 ts.setdefault(r['style'],set()).add(t)
print(z['browser'],'24 actual geometries, classic reference widths',ts,'PASS')
