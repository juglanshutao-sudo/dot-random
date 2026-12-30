import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==16
maxerr=0;lengthdiff={}
for x in z['cases']:
 r=x['actual'];natural=r[0];n=len(natural['chars']);L=natural['span'];w=x['len']
 for a in r[1:]:
  assert abs(a['span']-w)<.15
  lengthdiff.setdefault(a['id'],[]).append(abs(a['computed']-w))
  for i,(o,c) in enumerate(zip(natural['chars'],a['chars'])):
   for name in ['a','b']:
    d=o[name][0]-90;expected=90+d*w/L if a['id']=='glyphs' else 90+d+i*(w-L)/(n-1);maxerr=max(maxerr,abs(c[name][0]-expected))
assert maxerr<.15
print(z['browser'],'16 triplets; 48 text geometries; max char position error',maxerr,'computed length vs target max',{k:max(v) for k,v in lengthdiff.items()},'PASS')
