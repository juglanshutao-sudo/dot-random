import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/layout.json').read_text())
assert len(d['cases'])==132
for k in d['cases']:
 w,l,r,g,c=k['input'];h=g if c=='inherit' else int(c)
 actual=k['actual'];p=[(0,l),(l+g,w-r-g),(w-r,w)]
 # independently derive lines as gap-midpoints, place child gaps symmetrically
 m1=(p[0][1]+p[1][0])/2;m2=(p[1][1]+p[2][0])/2
 expected=[[(a,b-a) for a,b in p],[(0,m1-h/2),(m1+h/2,m2-m1-h),(m2+h/2,w-m2-h/2)],[(i*(w+h)/3,(w-2*h)/3) for i in range(3)]]
 for row,exp in zip(['parent','subgrid','independent'],expected):
  for z,(x,wd) in zip(actual[row],exp):assert abs(z['x']-x)<.06 and abs(z['w']-wd)<.06,(k,row,exp)
print('132 saved layouts, 1188 native item rectangles independently reconstructed via parent gap midpoints PASS')
