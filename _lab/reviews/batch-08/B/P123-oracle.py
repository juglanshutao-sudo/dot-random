import json,random,subprocess,itertools,collections
rng=random.Random(18)
cases=[]
for i in range(120):
 r,c,g=rng.randrange(1,13),rng.randrange(1,13),rng.randrange(41)
 I=[dict(id=f'i{j}',row=rng.randrange(1,r+2),col=rng.randrange(1,c+2),rowSpan=rng.randrange(1,6),colSpan=rng.randrange(1,6))for j in range(rng.randrange(41))]
 cases.append([r,c,g,I])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([r,c,g,I])=>{let a=M.analyze(r,c,g,I.map(x=>Object.values(x).join(',')).join('\\n'));return {a,css:a.valid?M.css(a):null}})))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (r,c,g,I),o in zip(cases,out):
 items=[dict(**x,rowEnd=x['row']+x['rowSpan'],colEnd=x['col']+x['colSpan'])for x in I];ok=[x for x in items if x['rowEnd']<=r+1 and x['colEnd']<=c+1];out=[x['id']for x in items if x not in ok]
 cell=lambda x,y:[a['id']for a in ok if a['row']<=x<a['rowEnd'] and a['col']<=y<a['colEnd']]
 cells=[[cell(x,y)for y in range(1,c+1)]for x in range(1,r+1)]
 overlap={}
 for a,b in itertools.combinations(ok,2):
  cellsboth=[[x,y]for x in range(max(a['row'],b['row']),min(a['rowEnd'],b['rowEnd']))for y in range(max(a['col'],b['col']),min(a['colEnd'],b['colEnd']))]
  if cellsboth:overlap[(a['id'],b['id'])]=cellsboth
 used=sum(bool(z)for line in cells for z in line);oc=sum(len(z)>1 for line in cells for z in line)
 result=o['a']
 assert {tuple(x['ids']):x['cells']for x in result['pairs']}==overlap
 e=dict(rows=r,cols=c,gap=g,items=items,cells=cells,outside=out,used=used,overlapCells=oc,valid=not out and not oc)
 assert {k:v for k,v in result.items()if k!='pairs'}==e
 if e['valid']:
  assert f'gap: {g}px;'in o['css'] and all(f'grid-row: {x["row"]} / {x["rowEnd"]}; grid-column: {x["col"]} / {x["colEnd"]};'in o['css']for x in items)
 else:assert o['css']is None
print(len(cases),'random grid cases independently rectangle intersection/occupancy, overlap pair cell coordinates, used/overflow and CSS gate')
