import random,json,subprocess
rng=random.Random(43)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def make(depth=0,inside_has=False,top=True):
 # Generate known valid restricted selector AST and derive specificity at generation (independent of parser).
 n=rng.randrange(1,4);parts=[];v=(0,0,0)
 for i in range(n):
  prefix=rng.choice(['','*','div','a','button']);p=prefix;q=(0,0,1)if prefix not in ('','*')else(0,0,0)
  for j in range(rng.randrange(1,4)):
   choices=['#id','.cls','[data-x]','[type="submit"]',':hover',':first-child']
   if depth<2:choices+=[':is',':not',':where']+([]if inside_has else[':has'])
   t=rng.choice(choices)
   if t in [':is',':not',':where',':has']:
    z=[make(depth+1,inside_has or t==':has',False)for _ in range(rng.randrange(1,4))]
    rel=['> ','+ ','~ ','']if t==':has'else['']
    p+=t+'('+', '.join(rng.choice(rel)+s for s,k in z)+')'
    if t!=':where':q=add(q,max(k for s,k in z))
   else:p+=t;q=add(q,(1,0,0)if t.startswith('#')else(0,1,0))
  parts.append(p);v=add(v,q)
 s=parts.pop(0)
 for p in parts:s+=rng.choice([' ',' > ',' + ',' ~ '])+p
 if top and rng.random()<.1:s+='::before';v=add(v,(0,0,1))
 return s,v
cases=[make()for _ in range(180)];cases=[(s,v)for s,v in cases if len(s)<=2000]
cases.extend([(':where(#a,.b,div)',(0,0,0)),('div:is(.a,#a) > a:not([href],.x):hover',(1,2,2)),('a:has(> .x,#y)',(1,0,1))])
bad=[':has(:has(.x))','a::before:hover','a::before > b','a:is(::before)','a, b','a:nth-child(2)','a[foo="x" i]','a\\:x','a >','a:is()','a[]','a:not(>b)']
js="""const M=require('./model');let [d,b]=JSON.parse(require('fs').readFileSync(0,'utf8')); console.log(JSON.stringify([d.map(s=>{try{return M.calc(s)}catch(e){return e.message}}),b.map(s=>{try{M.calc(s);return true}catch{return false}})]))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([[s for s,v in cases],bad]),text=True,check=True,capture_output=True).stdout)
for (s,v),r in zip(cases,o):assert r==list(v),(s,v,r)
assert z==[False]*len(bad),z
print(len(cases),'generated AST selector specificity independent tuple aggregation, nested function max/where and 12 invalid/restricted cases')
