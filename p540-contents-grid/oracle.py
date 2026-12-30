import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(d['cases'])==36
maxerr=0
for z in d['cases']:
 r=z['actual'];n=z['n'];gap=z['gap'];f=z['flat'];w=r['width'];step=(w+gap)/n
 for i,item in enumerate(r['items']):
  j=i if f else [0,1,1,1,2][i];x=(j%n)*step;y=(j//n)*(40+gap)+(0 if f or i in [0,4] else (i-1)*16);h=40 if f or i in [0,4] else 16;e=[x,y,step-gap,h]
  maxerr=max(maxerr,*[abs(a-b) for a,b in zip(item,e)])
 assert r['domCount']==3 and r['wrapper']==(0 if f else 1)
assert maxerr<.1
print(d['browser'],'36 actual native grids, max error',maxerr,'PASS')
