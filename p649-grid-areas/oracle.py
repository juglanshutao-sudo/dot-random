import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==14
bad=0
for q in z['cases']:
 r=q['actual'];rows=[s.split() for s in r['c']];valid=all(len(x)==3 for x in rows)
 for n in ['a','b','c']:
  xy={(x,y) for y,row in enumerate(rows) for x,k in enumerate(row) if k==n}
  if not xy:valid=False;continue
  xs,ys=zip(*xy);full={(x,y) for x in range(min(xs),max(xs)+1) for y in range(min(ys),max(ys)+1)};valid &= xy==full
 assert r['supports']==valid and bool(r['accepted'])==valid
 if not valid:bad+=1;rows=[['a','a','b'],['c','c','b']]
 assert r['computed']==' '.join('"'+ ' '.join(s)+'"' for s in rows)
 for a in r['items']:
  xy=[(x,y) for y,row in enumerate(rows) for x,k in enumerate(row) if k==a['name']];xs,ys=zip(*xy);nx=max(xs)-min(xs)+1;ny=max(ys)-min(ys)+1
  assert a['rect']==[66*min(xs),48*min(ys),66*nx-6,48*ny-6]
print(z['browser'],'14 native candidate states,',bad,'invalid parser-rejected baseline fallbacks and exact rects PASS')
