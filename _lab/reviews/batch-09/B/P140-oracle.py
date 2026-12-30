import json,random,subprocess
rng=random.Random(43);cases=[];expected=[]
for i in range(100):
 x=rng.randrange(-100,100);y=rng.randrange(-50,50);w=rng.randrange(2,12);h=rng.randrange(2,12)
 R=[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]]
 H=[[x+1,y+.2],[x+1,y+.8],[x+w-.5,y+.8],[x+w-.5,y+.2],[x+1,y+.2]]
 flip=i%2==0;hole=i%3==0
 if flip:R=R[::-1]
 if hole:H=H[::-1]
 P={'type':'Polygon','coordinates':[R,H]}
 if i%4==0:P['bbox']=[x,y,x+w,y+h]
 # Vary wrapping root Feature / geometry / FeatureCollection; verify path-specific warnings exactly once.
 if i%3==0:
  obj=P;path='$';fc=False;f=False
 elif i%3==1:
  obj=dict(type='Feature',properties=None,geometry=P,bbox=[x,y,x+w,y+h]);path='$/geometry';fc=False;f=True
 else:
  obj=dict(type='FeatureCollection',features=[dict(type='Feature',properties={},geometry=P)],bbox=[x,y,x+w,y+h]);path='$/features/0/geometry';fc=True;f=False
 cases.append(obj);issues=[]
 if f or fc:issues.append(('$','bbox-unchecked'))
 if 'bbox'in P:issues.append((path,'bbox-unchecked'))
 rings=[]
 for j,r in enumerate([R,H]):
  A=sum(a[0]*b[1]-b[0]*a[1]for a,b in zip(r,r[1:]))/2
  outer=j==0;direction='CCW'if A>0 else 'CW';p=path+'/coordinates/'+str(j)
  if (A>0)!=outer:issues.append((p,'orientation'))
  rings.append(dict(path=p,role='外环'if outer else '内环',points=5,closed=True,direction=direction,area=A))
 expected.append((obj['type'],1,10,10,[x,y,x+w,y+h],rings,issues))
cases.extend([dict(type='Point',coordinates=[181,0]),dict(type='LineString',coordinates=[[0,0],[1,2]]),dict(type='Polygon',coordinates=[[[0,0],[1,0],[0,1],[1,1]]]),dict(type='Polygon',coordinates=[[[170,0],[-170,0],[-170,1],[170,0]]]),dict(type='MultiPolygon',coordinates=[[[[0,0],[2,0],[2,2],[0,0]]],[[[10,10],[12,10],[12,12],[10,10]]]])])
expected.extend([
 ('Point',1,1,0,None,[],[('$/coordinates','coordinate')]),
 ('LineString',1,2,2,[0,0,1,2],[],[]),
 ('Polygon',1,4,4,[0,0,1,1],[dict(path='$/coordinates/0',role='外环',points=4,closed=False,direction='未判断',area=None)],[('$/coordinates/0','open-ring')]),
 ('Polygon',1,4,4,[-170,0,170,1],[dict(path='$/coordinates/0',role='外环',points=4,closed=True,direction='未判断',area=None)],[('$/coordinates/0','direction-skipped')]),
 ('MultiPolygon',2 if False else 1,8,8,[0,0,12,12],[dict(path=f'$/coordinates/{i}/0',role='外环',points=4,closed=True,direction='CCW',area=2)for i in range(2)],[])
])
bad=[{},dict(type='Polygon',coordinates=[]),dict(type='LineString',coordinates=[[0,0]]),dict(type='GeometryCollection',geometries=[]),dict(type='Point',coordinates=[1,2],crs={}),dict(type='Feature',properties=None,geometry=None)]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(s=>{try{return M.audit(JSON.stringify(s))}catch(e){return null}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):
 typ,g,n,v,bo,rs,is_=e
 assert (r['type'],r['geometries'],r['positions'],r['validPositions'],r['bounds'],[(x['path'],x['code'])for x in r['issues']])==(typ,g,n,v,bo,is_),(r,e)
 for a,b in zip(r['rings'],rs):
  assert {k:v for k,v in a.items()if k!='area'}=={k:v for k,v in b.items()if k!='area'}
  assert a['area']==b['area']or abs(a['area']-b['area'])<1e-10
 assert len(r['rings'])==len(rs)
assert o[len(cases):]==[None]*len(bad)
print(len(cases),'geometry audit fixtures independent shoelace orientation/holes and coordinate minmax, one bbox warning per object, invalid ring/antimeridian/6 out-of-subset reject')
