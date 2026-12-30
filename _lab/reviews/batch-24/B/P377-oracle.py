import random,json,subprocess
r=random.Random(75);Q=[];expected=[]
for j in range(160):
 W=r.randint(1,12);H=r.randint(1,12);grid={};rows=[];cells=[]
 for y in range(H):
  row=[]
  for x in range(W):
   if (x,y) in grid:continue
   # first row width1 ensures all columns anchored; keep last column unit height for each row.
   widths=[v for v in range(1,W-x+1) if all((k,y) not in grid for k in range(x,x+v))]
   w=1 if y==0 or x==W-1 else r.choice(widths)
   h=1 if x+w==W else r.randint(1,H-y)
   name='A'+str(len(cells)+1)
   row.append([w,h]);cells.append(dict(id=name,x=x,y=y,w=w,h=h))
   for yy in range(y,y+h):
    for xx in range(x,x+w):assert (xx,yy) not in grid;grid[xx,yy]=name
  rows.append(row)
 Q.append([W,rows]);expected.append({'W':W,'H':H,'cells':cells,'slots':[[grid[x,y] for x in range(W)] for y in range(H)]})
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.calc(...x))))"],input=json.dumps(Q).encode()))
for z,e in zip(out,expected):assert z==e
print('PASS 160 independent constructed rectangular tilings with exact anchors/slots, 12×12')
