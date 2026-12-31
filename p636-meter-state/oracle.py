import pathlib,json,decimal
D=decimal.Decimal
z=json.loads((pathlib.Path(__file__).parent/'evidence/states.json').read_text());assert len(z['cases'])==960 and len(z['ax'])==8
def parse(s,d):
 try:return D(s)
 except:return D(d)
def clip(x,lo,hi):return sorted([x,lo,hi])[1]
zero=0
for c in z['cases']:
 r=c['actual'];a=r['raw'];m=parse(a['min'],0);M=max(m,parse(a['max'],1));l=clip(parse(a['low'],m),m,M);h=clip(parse(a['high'],M),l,M)
 ex={'min':m,'max':M,'low':l,'high':h,'value':clip(parse(a['value'],0),m,M),'optimum':clip(parse(a['optimum'],(m+M)/2),m,M)}
 assert all(D(str(r['native'][k]))==v for k,v in ex.items()) and r['labelCount']==1
 zero+=m==M
for w in [1440,320]:
 ar=[a for a in z['ax'] if a['viewport']==w];assert len(ar)==4
 for a,e in zip(ar,[(1,1,2,3),(1,1,3,4),(0,0,0,0),(4,2,1,1)]):
  r=a['actual'];assert tuple(r[k] for k in ['i','j','k','l'])==e
  n=r['native'];p={q['name']:q['value']['value'] for q in a['properties'] if 'value' in q['value']}
  assert a['role']['value']=='meter' and a['name']['value']=='实验量表' and p['valuemin']==n['min'] and p['valuemax']==n['max'] and a['value']['value']==n['value']
print(z['browser'],'960 native normalization states; min=max',zero,'8 intended actual AX value/name/min/max states PASS')
