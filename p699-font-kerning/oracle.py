import json,pathlib,collections
j=json.loads((pathlib.Path(__file__).parent/'evidence/raw.json').read_text());g=collections.defaultdict(list);f=set();pairs={}
for c in j['cases']:
 a=c['actual'];m=a['measure'];d=m['normal']['width']-m['none']['width'];e=m['auto']['width']-m['none']['width'];assert abs(d-a['delta'])<1e-9 and abs(e-a['autoDelta'])<1e-9
 for k,v in m.items():assert abs(v['width']-v['range'])<.04 and v['css']==k
 for v in c['fonts'].values():
  for z in v:f.add(z['familyName'])
 g[a['font'],a['size']].append((d,e));pairs.setdefault((a['font'],a['size'],a['text']),[]).append((d,e))
assert all(len(v)==2 and v[0]==v[1] for v in pairs.values())
print(j['browser'],len(j['cases']),'dual width actual samples verified; fonts',sorted(f))
for k,v in sorted(g.items()):print(k,'normal≠none',sum(d!=0 for d,e in v),'/',len(v),'auto≠normal',sum(e!=d for d,e in v),'normal range',min(d for d,e in v),max(d for d,e in v))
