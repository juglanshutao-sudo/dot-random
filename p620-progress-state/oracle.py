import pathlib,json,decimal
D=decimal.Decimal
z=json.loads((pathlib.Path(__file__).parent/'evidence/states.json').read_text());assert len(z['cases'])==96 and len(z['ax'])==8
def parse(s,fallback):
 try:return D(s)
 except:return D(fallback)
for c in z['cases']:
 r=c['actual'];m=parse(r['rawMax'],1);m=m if m>0 else D(1);v=min(max(parse(r['rawValue'],0),D(0)),m);ind=r['rawValue'] is None
 assert D(str(r['max']))==m and D(str(r['value']))==v and r['indeterminate']==ind and abs(r['position']-(-1 if ind else float(v/m)))<1e-12
for a in z['ax']:
 r=a['actual'];p={q['name']:q['value']['value'] for q in a['properties'] if 'value' in q['value']};assert a['role']['value']=='progressbar' and a['name']['value']=='实验进度' and p['valuemin']==0 and p['valuemax']==r['max']
 assert (a['value'] is None if r['indeterminate'] else a['value']['value']==r['value'])
print(z['browser'],'96 native DOM states plus 8 actual AX role/name/min/max/value snapshots; indeterminate AX value absent PASS')
