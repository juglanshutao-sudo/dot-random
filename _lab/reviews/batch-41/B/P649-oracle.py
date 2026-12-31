import json,itertools,subprocess
def valid(rows):
 a=[r.split()for r in rows];n=len(a)
 if n!=2 or any(len(x)!=3 for x in a):return False
 for name in 'abc':
  pts={(y,x)for y,r in enumerate(a)for x,v in enumerate(r)if v==name}
  if not pts:return False
  y,x=zip(*pts)
  if pts!=set(itertools.product(range(min(y),max(y)+1),range(min(x),max(x)+1))):return False
 return True
def check(r):
 v=valid(r['c']);assert v==r['supports']==bool(r['accepted'])
 rows=r['c']if v else ['a a b','c c b'];assert r['computed']==' '.join('"'+s+'"'for s in rows)
 for item in r['items']:
  pts=[(x,y)for y,row in enumerate(rows)for x,k in enumerate(row.split())if k==item['name']]
  xx,yy=zip(*pts);xmin,xmax=min(xx),max(xx);ymin,ymax=min(yy),max(yy)
  assert item['rect']==[66*xmin,48*ymin,66*(xmax-xmin)+60,48*(ymax-ymin)+42]
if __name__=='__main__':
 cases=json.load(open('evidence/geometry.json'))['cases'];assert len(cases)==14
 for r in cases:check(r['actual'])
 tests=[[' '.join(v[:3]),' '.join(v[3:])]for v in itertools.product('abc.',repeat=6)]
 js="const m=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>m.valid(v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(tests),text=True,capture_output=True,check=True).stdout);assert out==list(map(valid,tests))
 print('PASS 14 archived actual CSS parse/CSSOM/geometry; exhaustive 4096 fixed alphabet matrices independent set-rectangle rule')
