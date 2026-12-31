import json,pathlib
j=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());cases=j['cases']
for c in cases:
 a=c['actual'];minimum=a['intrinsic'] if a['min']=='auto' and a['overflow'] in ('clip','visible') else 0;assert abs(a['actual']-max(minimum,a['w']-60))<.04
print(j['browser'],len(cases),'independent minimum geometry PASS; actual overflow cases',sum(c['actual']['actual']+60>c['actual']['w']+.04 for c in cases))
