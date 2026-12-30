import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/events.json').read_text());ids=['A1','A2','A3','B1','B2','B3','C1','C2']
expects=['','A1','A1 A2','A1 A2 A3','A1 A2 A3 B1','A1 A2 A3 B2','A1 A2 A3 B2 C1','A1 A2 A3 B2 C2','A1 A2 A3 B3 C2','A1 A2 A3 C2','A1 A2 A3 B1 C2','']
assert len(z['cases'])==24
for w in [1440,320]:
 rows=[r for r in z['cases'] if r['viewport']==w]
 for r,e in zip(rows,expects):
  n=r['native'];opened=[id for id,f in zip(ids,n['flags']) if f];assert opened==e.split() and n['counts']==[sum(x.startswith(g) for x in opened) for g in 'ABC'] and n['counts'][1]<=1 and n['counts'][2]<=1 and len(r['logs'])<=16
print(z['browser'],'24 actual native flags reconstructed and independent named group invariants PASS')
